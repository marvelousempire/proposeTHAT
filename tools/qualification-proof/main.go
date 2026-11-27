// Read-only evidence consistency gate; no execution, network, or release authority.
package main

import (
	"bytes"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strings"
)

type Artifact struct {
	Path   string `json:"path"`
	SHA256 string `json:"sha256"`
}
type Execution struct {
	Trace         string `json:"trace"`
	CommandSHA256 string `json:"command_sha256"`
	ExpectedExit  int    `json:"expected_exit"`
}
type Readback struct {
	Path string `json:"path"`
	ID   string `json:"id"`
}
type Manifest struct {
	Schema     string      `json:"schema"`
	Artifacts  []Artifact  `json:"artifacts"`
	Executions []Execution `json:"executions"`
	Readbacks  []Readback  `json:"readbacks"`
}
type Call struct {
	Function struct {
		Name      string `json:"name"`
		Arguments string `json:"arguments"`
	} `json:"function"`
}
type Message struct {
	Role    string `json:"role"`
	Tool    string `json:"tool"`
	Content string `json:"content"`
	Calls   []Call `json:"tool_calls"`
}

func digest(b []byte) string { h := sha256.Sum256(b); return hex.EncodeToString(h[:]) }
func read(root, name string) ([]byte, error) {
	if name == "" || filepath.IsAbs(name) {
		return nil, fmt.Errorf("relative evidence path required: %q", name)
	}
	p, e := filepath.EvalSymlinks(filepath.Join(root, name))
	if e != nil {
		return nil, e
	}
	rel, e := filepath.Rel(root, p)
	if e != nil || rel == ".." || strings.HasPrefix(rel, ".."+string(os.PathSeparator)) {
		return nil, fmt.Errorf("evidence escapes root")
	}
	f, e := os.Open(p)
	if e != nil {
		return nil, e
	}
	defer f.Close()
	s, e := f.Stat()
	if e != nil {
		return nil, e
	}
	if !s.Mode().IsRegular() || s.Size() > 64*1024*1024 {
		return nil, fmt.Errorf("evidence must be bounded regular file")
	}
	return io.ReadAll(f)
}
func validate(root string, m Manifest) error {
	canonical, err := filepath.EvalSymlinks(root)
	if err != nil || !filepath.IsAbs(canonical) {
		return fmt.Errorf("absolute existing evidence root required")
	}
	root = canonical
	if m.Schema != "proposethat.qualification-proof/v1" || len(m.Artifacts) == 0 || len(m.Executions) == 0 || len(m.Readbacks) == 0 {
		return fmt.Errorf("incomplete proof contract")
	}
	seen := map[string]bool{}
	for _, a := range m.Artifacts {
		if seen[a.Path] {
			return fmt.Errorf("duplicate artifact")
		}
		seen[a.Path] = true
		b, e := read(root, a.Path)
		if e != nil {
			return e
		}
		if len(a.SHA256) != 64 || digest(b) != a.SHA256 {
			return fmt.Errorf("artifact hash mismatch: %s", a.Path)
		}
	}
	for _, x := range m.Executions {
		if len(x.CommandSHA256) != 64 {
			return fmt.Errorf("invalid command digest")
		}
		b, e := read(root, x.Trace)
		if e != nil {
			return e
		}
		var t struct {
			Messages []Message `json:"messages"`
		}
		if e = json.Unmarshal(b, &t); e != nil {
			return e
		}
		found := false
		for i, msg := range t.Messages {
			if msg.Role != "assistant" || i+1 >= len(t.Messages) {
				continue
			}
			next := t.Messages[i+1]
			if next.Role != "tool" || next.Tool != "terminal" {
				continue
			}
			for _, call := range msg.Calls {
				if call.Function.Name != "terminal" {
					continue
				}
				var args struct {
					Command string `json:"command"`
				}
				if json.Unmarshal([]byte(call.Function.Arguments), &args) != nil || digest([]byte(args.Command)) != x.CommandSHA256 {
					continue
				}
				var result struct {
					Exit  *int `json:"exit_code"`
					Error any  `json:"error"`
				}
				if json.Unmarshal([]byte(next.Content), &result) == nil && result.Exit != nil && *result.Exit == x.ExpectedExit && result.Error == nil {
					found = true
				}
			}
		}
		if !found {
			return fmt.Errorf("matching actual command/result missing: %s", x.CommandSHA256)
		}
	}
	for _, r := range m.Readbacks {
		b, e := read(root, r.Path)
		if e != nil {
			return e
		}
		var v struct {
			ID        string `json:"id"`
			Research  *bool  `json:"research_completed"`
			Authority struct {
				Trade *bool `json:"trade_execution"`
				Score *bool `json:"score_influence"`
			} `json:"authority"`
		}
		if json.Unmarshal(b, &v) != nil || v.ID != r.ID || !strings.HasPrefix(v.ID, "mcpt-") || v.Research == nil || *v.Research || v.Authority.Trade == nil || *v.Authority.Trade || v.Authority.Score == nil || *v.Authority.Score {
			return fmt.Errorf("owner readback/authority invalid: %s", r.Path)
		}
	}
	return nil
}
func main() {
	root := flag.String("root", "", "explicit private evidence directory")
	name := flag.String("manifest", "", "relative proof manifest")
	flag.Parse()
	canonical, e := filepath.EvalSymlinks(*root)
	if e == nil && filepath.IsAbs(canonical) {
		var b []byte
		b, e = read(canonical, *name)
		if e == nil {
			var m Manifest
			d := json.NewDecoder(bytes.NewReader(b))
			d.DisallowUnknownFields()
			e = d.Decode(&m)
			if e == nil {
				var extra any
				if d.Decode(&extra) != io.EOF {
					e = fmt.Errorf("trailing JSON")
				}
			}
			if e == nil {
				e = validate(canonical, m)
			}
		}
	} else if e == nil {
		e = fmt.Errorf("absolute root required")
	}
	if e != nil {
		_ = json.NewEncoder(os.Stdout).Encode(map[string]any{"verified": false, "error": e.Error()})
		os.Exit(1)
	}
	_ = json.NewEncoder(os.Stdout).Encode(map[string]any{"verified": true, "scope": "local evidence consistency; not signed attestation, production adoption or release permission"})
}
