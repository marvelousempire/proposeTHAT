// Read-only arithmetic MicroSlice: models only, never a hardware benchmark.
package main

import (
    "encoding/json"
    "fmt"
    "math"
    "os"
)

type Scenario struct { Streams, Width, Height, FPS int; BytesPerPixel, LinkGbps float64 }
type Budget struct {
    RawGbps float64 `json:"raw_gbps"`
    LinkFraction float64 `json:"ideal_link_fraction"`
    FrameMs float64 `json:"single_frame_serialization_ms"`
    PeriodMs float64 `json:"frame_period_ms"`
    FitsIdeal bool `json:"fits_ideal_link"`
}
func camera(s Scenario) (Budget, error) {
    if s.Streams < 1 || s.Streams > 64 || s.Width < 1 || s.Width > 8192 || s.Height < 1 || s.Height > 8192 || s.FPS < 1 || s.FPS > 240 || s.BytesPerPixel <= 0 || s.BytesPerPixel > 16 || s.LinkGbps <= 0 || s.LinkGbps > 1000 || math.IsNaN(s.BytesPerPixel) || math.IsNaN(s.LinkGbps) {
        return Budget{}, fmt.Errorf("invalid bounded scenario")
    }
    bits := float64(s.Width)*float64(s.Height)*s.BytesPerPixel*8
    raw := bits*float64(s.Streams)*float64(s.FPS)/1e9
    return Budget{raw,raw/s.LinkGbps,bits/(s.LinkGbps*1e9)*1000,1000/float64(s.FPS),raw<s.LinkGbps},nil
}
func weightsGB(paramsB, bits float64) float64 { return paramsB*bits/8 }
func kvGiB(layers, heads, dim, bytes, tokens float64) float64 { return 2*layers*heads*dim*bytes*tokens/math.Pow(2,30) }
func closeTo(a,b float64) bool { return math.Abs(a-b)<1e-8 }
func main() {
    if len(os.Args)!=2 || os.Args[1]!="--self-test" { fmt.Fprintln(os.Stderr,"usage: budget --self-test (fixed synthetic arithmetic only)"); os.Exit(2) }
    a,e1:=camera(Scenario{4,1920,1080,30,4,5})
    b,e2:=camera(Scenario{4,1920,1080,30,1.5,5})
    c,e3:=camera(Scenario{4,3840,2160,30,4,25})
    d,e4:=camera(Scenario{4,1920,1080,30,4,10})
    _,e5:=camera(Scenario{0,1920,1080,30,4,5})
    _,e6:=camera(Scenario{4,1920,1080,30,math.NaN(),5})
    _,e7:=camera(Scenario{4,1920,1080,30,4,0})
    _,e8:=camera(Scenario{4,1920,1080,30,4,math.Inf(1)})
    w:=weightsGB(27,4); k:=kvGiB(32,8,128,2,131072)
    checks:=map[string]bool{"bgra_5gbe_refuses_ideal_fit":e1==nil && closeTo(a.RawGbps,7.962624) && !a.FitsIdeal,"nv12_5gbe_ideal_fit":e2==nil && closeTo(b.RawGbps,2.985984) && b.FitsIdeal,"4k_25gbe_refuses_ideal_fit":e3==nil && closeTo(c.RawGbps,31.850496) && !c.FitsIdeal,"bgra_10gbe_ideal_fit":e4==nil && d.FitsIdeal && closeTo(d.FrameMs,6.63552),"invalid_zero_streams":e5!=nil,"invalid_nan_bpp":e6!=nil,"invalid_zero_link":e7!=nil,"invalid_infinite_link":e8!=nil,"27b_weight_floor":closeTo(w,13.5),"illustrative_128k_kv":closeTo(k,16),"reference_speed_ratio":closeTo(9420.0/1476.0,6.382113821138211),"metadata_rate":closeTo(4*30*1024*8/1e6,.98304)}
    for _,ok:=range checks { if !ok { fmt.Fprintln(os.Stderr,"FAIL: arithmetic self-test");os.Exit(1) } }
    report:=map[string]any{"schema":"proposethat.thor-budget/v1","scope":"calculation-only; ideal uncompressed transport and generic memory model, no device or model tested","checks":checks,"bgra_5gbe":a,"nv12_5gbe":b,"4k_25gbe":c,"bgra_10gbe":d,"dense_weight_floor_gb":w,"illustrative_kv_gib":k,"decision":"HOLD: actual owner measurements needed"}
    if err:=json.NewEncoder(os.Stdout).Encode(report);err!=nil { fmt.Fprintln(os.Stderr,err);os.Exit(1) }
}
