.DEFAULT_GOAL := check
.PHONY: check build test clean
check: build test
build:
	mkdir -p build
	CGO_ENABLED=0 GO111MODULE=off go build -trimpath -o build/resolver-native candidate.go
	GOOS=wasip1 GOARCH=wasm CGO_ENABLED=0 GO111MODULE=off go build -trimpath -o build/resolver.wasm candidate.go
test:
	@test "$$(git hash-object owner/tools/resolver-matrix/construction.mjs)" = d45d7df7ef71c84f88af4e6b2efd535aeeb500ce
	@test "$$(git hash-object owner/tools/resolver-matrix/construction.test.mjs)" = b5d951daff668a78a536adb596beff098b57a4bd
	node --test owner/tools/resolver-matrix/construction.test.mjs
	go vet candidate.go
	node qualify.mjs
clean:
	rm -f build/resolver-native build/resolver.wasm
