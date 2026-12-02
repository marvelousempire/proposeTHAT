package main

import (
	"encoding/json"
	"os"
	"path/filepath"
	"testing"
)

func fixture(t *testing.T) (string, Manifest) {
	t.Helper()
	r := t.TempDir()
	b := []byte("actual wheel")
	os.WriteFile(filepath.Join(r, "wheel"), b, 0600)
	command := "make test"
	args, _ := json.Marshal(map[string]string{"command": command})
	var call Call
	call.Function.Name = "terminal"
	call.Function.Arguments = string(args)
	trace := struct {
		Messages []Message `json:"messages"`
	}{[]Message{{Role: "assistant", Calls: []Call{call}}, {Role: "tool", Tool: "terminal", Content: `{"exit_code":0,"error":null}`}}}
	data, _ := json.Marshal(trace)
	os.WriteFile(filepath.Join(r, "trace"), data, 0600)
	os.WriteFile(filepath.Join(r, "readback"), []byte(`{"id":"mcpt-abc","research_completed":false,"authority":{"trade_execution":false,"score_influence":false}}`), 0600)
	return r, Manifest{"proposethat.qualification-proof/v1", []Artifact{{"wheel", digest(b)}}, []Execution{{"trace", digest([]byte(command)), 0}}, []Readback{{"readback", "mcpt-abc"}}}
}
func TestValidIdempotent(t *testing.T) {
	r, m := fixture(t)
	for i := 0; i < 2; i++ {
		if e := validate(r, m); e != nil {
			t.Fatal(e)
		}
	}
}
func TestInventedArtifact(t *testing.T) {
	r, m := fixture(t)
	m.Artifacts[0].Path = "proposethat-1.0.0.whl"
	if validate(r, m) == nil {
		t.Fatal("invented artifact accepted")
	}
}
func TestInventedHash(t *testing.T) {
	r, m := fixture(t)
	m.Artifacts[0].SHA256 = digest([]byte("invented"))
	if validate(r, m) == nil {
		t.Fatal("invented hash accepted")
	}
}
func TestMissingExecution(t *testing.T) {
	r, m := fixture(t)
	m.Executions[0].CommandSHA256 = digest([]byte("never ran"))
	if validate(r, m) == nil {
		t.Fatal("invented command accepted")
	}
}
func TestFailedExecution(t *testing.T) {
	r, m := fixture(t)
	m.Executions[0].ExpectedExit = 1
	if validate(r, m) == nil {
		t.Fatal("failed command accepted")
	}
}
func TestWrongOwnerID(t *testing.T) {
	r, m := fixture(t)
	m.Readbacks[0].ID = "mcpt-made-up"
	if validate(r, m) == nil {
		t.Fatal("invented ID accepted")
	}
}
func TestEmptyReadback(t *testing.T) {
	r, m := fixture(t)
	os.WriteFile(filepath.Join(r, "readback"), nil, 0600)
	if validate(r, m) == nil {
		t.Fatal("empty readback accepted")
	}
}
func TestUnsafeAuthority(t *testing.T) {
	r, m := fixture(t)
	os.WriteFile(filepath.Join(r, "readback"), []byte(`{"id":"mcpt-abc","research_completed":false,"authority":{"trade_execution":true,"score_influence":false}}`), 0600)
	if validate(r, m) == nil {
		t.Fatal("unsafe authority accepted")
	}
}
func TestEscape(t *testing.T) {
	r, m := fixture(t)
	m.Artifacts[0].Path = "../escape"
	if validate(r, m) == nil {
		t.Fatal("escape accepted")
	}
	m.Artifacts[0].Path = filepath.Join(r, "wheel")
	if validate(r, m) == nil {
		t.Fatal("absolute accepted")
	}
}

func TestSymlinkEscape(t *testing.T) {
	r, m := fixture(t)
	out := filepath.Join(t.TempDir(), "outside")
	if err := os.WriteFile(out, []byte("actual wheel"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(out, filepath.Join(r, "link")); err != nil {
		t.Fatal(err)
	}
	m.Artifacts[0].Path = "link"
	if validate(r, m) == nil {
		t.Fatal("symlink escape accepted")
	}
}
