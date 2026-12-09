// Independent, bounded JSON-wire specimen. Not the language owner or a dispatcher.
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"io"
	"math"
	"os"
	"reflect"
	"strconv"
	"strings"
	"time"
	"unicode/utf16"
	"unicode/utf8"
)

type M = map[string]any

const maxSafe = 9007199254740991

func word(v any) bool {
	s, ok := v.(string)
	return ok && len(utf16.Encode([]rune(s))) <= 256 && strings.Trim(s, "\t\n\v\f\r \u00a0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000\ufeff") != ""
}
func fields(m M, names ...string) bool {
	if len(m) != len(names) {
		return false
	}
	for _, s := range names {
		if _, ok := m[s]; !ok {
			return false
		}
	}
	return true
}
func calc(root any) M {
	seen := map[string]bool{}
	count := 0
	var visit func(any, int) (M, string)
	visit = func(n any, depth int) (M, string) {
		count++
		m, ok := n.(map[string]any)
		if count > 256 || depth > 24 || !ok || m == nil {
			return nil, "Invalid or oversized construction"
		}
		switch m["kind"] {
		case "literal":
			if !fields(m, "kind", "id", "amount", "unit", "origin") {
				return nil, "Unknown or incomplete node"
			}
			a, ok := m["amount"].(float64)
			if !ok || a < 0 || a > maxSafe || math.Trunc(a) != a || !word(m["id"]) || !word(m["unit"]) || !word(m["origin"]) {
				return nil, "Invalid literal"
			}
			id := m["id"].(string)
			if seen[id] {
				return nil, "Repeated source identity"
			}
			seen[id] = true
			if a == 0 {
				a = 0
			}
			history := M{"kind": "literal", "id": id, "amount": a, "unit": m["unit"], "origin": m["origin"]}
			return M{"amount": a, "unit": m["unit"], "expression": strconv.FormatInt(int64(a), 10), "history": history}, ""
		case "transfer":
			if !fields(m, "kind", "from", "to", "part") {
				return nil, "Unknown or incomplete node"
			}
			if !word(m["from"]) || !word(m["to"]) || m["from"] == m["to"] {
				return nil, "Invalid transfer"
			}
			p, e := visit(m["part"], depth+1)
			if e != "" {
				return nil, e
			}
			p["history"] = M{"kind": "transfer", "from": m["from"], "to": m["to"], "part": p["history"]}
			return p, ""
		case "sum":
			if !fields(m, "kind", "parts") {
				return nil, "Unknown or incomplete node"
			}
			ch, ok := m["parts"].([]any)
			if !ok || len(ch) < 2 {
				return nil, "Sum needs at least two parts"
			}
			if len(ch) > 256-count {
				return nil, "Invalid or oversized construction"
			}
			parts := make([]M, 0, len(ch))
			for _, x := range ch {
				p, e := visit(x, depth+1)
				if e != "" {
					return nil, e
				}
				parts = append(parts, p)
			}
			unit := parts[0]["unit"]
			for _, p := range parts {
				if p["unit"] != unit {
					return nil, "Units differ"
				}
			}
			var total float64
			expr := []string{}
			hist := []any{}
			for _, p := range parts {
				total += p["amount"].(float64)
				expr = append(expr, p["expression"].(string))
				hist = append(hist, p["history"])
			}
			if total > maxSafe {
				return nil, "Unsafe total"
			}
			return M{"amount": total, "unit": unit, "expression": "(" + strings.Join(expr, " + ") + ")", "history": M{"kind": "sum", "parts": hist}}, ""
		default:
			return nil, "Unknown or incomplete node"
		}
	}
	r, e := visit(root, 0)
	if e != "" {
		return M{"status": "HOLD", "reason": e, "sourceVerified": false, "executionAuthorized": false}
	}
	a := strconv.FormatInt(int64(r["amount"].(float64)), 10)
	f := r["expression"].(string)
	if f != a {
		f = a + " = " + f
	}
	r["status"] = "CALCULATED"
	r["formula"] = f
	r["sourceVerified"] = false
	r["executionAuthorized"] = false
	return r
}

// Refuse ambiguous JSON at the candidate boundary, before Go can replace
// a lone UTF-16 surrogate or silently accept duplicate object fields.
func strictWire(b []byte) bool {
	if !json.Valid(b) {
		return false
	}
	for i := 0; i < len(b); i++ {
		if b[i] != '"' {
			continue
		}
		for i++; i < len(b) && b[i] != '"'; i++ {
			if b[i] != '\\' {
				continue
			}
			i++
			if b[i] != 'u' {
				continue
			}
			n, e := strconv.ParseUint(string(b[i+1:i+5]), 16, 16)
			if e != nil {
				return false
			}
			i += 4
			if n >= 0xdc00 && n <= 0xdfff {
				return false
			}
			if n >= 0xd800 && n <= 0xdbff {
				if i+6 >= len(b) || b[i+1] != '\\' || b[i+2] != 'u' {
					return false
				}
				lo, e := strconv.ParseUint(string(b[i+3:i+7]), 16, 16)
				if e != nil || lo < 0xdc00 || lo > 0xdfff {
					return false
				}
				i += 6
			}
		}
	}
	d := json.NewDecoder(bytes.NewReader(b))
	d.UseNumber()
	var scan func(int) bool
	scan = func(depth int) bool {
		if depth > 96 {
			return false
		}
		t, e := d.Token()
		if e != nil {
			return false
		}
		if t == json.Delim('{') {
			seen := map[string]bool{}
			for d.More() {
				k, e := d.Token()
				key, ok := k.(string)
				if e != nil || !ok || seen[key] {
					return false
				}
				seen[key] = true
				if !scan(depth + 1) {
					return false
				}
			}
			z, e := d.Token()
			return e == nil && z == json.Delim('}')
		}
		if t == json.Delim('[') {
			for d.More() {
				if !scan(depth + 1) {
					return false
				}
			}
			z, e := d.Token()
			return e == nil && z == json.Delim(']')
		}
		return true
	}
	if !scan(0) {
		return false
	}
	_, e := d.Token()
	return e == io.EOF
}
func main() {
	b, e := io.ReadAll(io.LimitReader(os.Stdin, 4*1024*1024+1))
	if e != nil || len(b) > 4*1024*1024 || !utf8.Valid(b) || !strictWire(b) {
		fmt.Fprintln(os.Stderr, "invalid bounded input")
		os.Exit(2)
	}
	var cases []any
	if json.Unmarshal(b, &cases) != nil || cases == nil || len(cases) > 1024 {
		fmt.Fprintln(os.Stderr, "invalid case array")
		os.Exit(2)
	}
	out := make([]any, 0, len(cases))
	for _, v := range cases {
		out = append(out, calc(v))
	}
	if len(os.Args) > 1 && os.Args[1] == "bench" {
		if len(cases) != 1 {
			os.Exit(2)
		}
		for i := 0; i < 16; i++ {
			calc(cases[0])
		}
		times := []float64{}
		for batch := 0; batch < 5; batch++ {
			r := make([]M, 128)
			start := time.Now()
			for i := range r {
				r[i] = calc(cases[0])
			}
			ns := time.Since(start).Nanoseconds()
			for _, x := range r {
				if !reflect.DeepEqual(x, out[0]) {
					os.Exit(3)
				}
			}
			times = append(times, float64(ns)/128/1000)
		}
		json.NewEncoder(os.Stdout).Encode(M{"result": out[0], "batch_mean_us": times})
		return
	}
	json.NewEncoder(os.Stdout).Encode(out)
}
