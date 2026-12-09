import {WASI} from 'node:wasi';
import {readFile} from 'node:fs/promises';
const wasi=new WASI({version:'preview1',args:['resolver',...process.argv.slice(2)],env:{},preopens:{},returnOnExit:true});
const mod=await WebAssembly.compile(await readFile(new URL('./build/resolver.wasm',import.meta.url)));
const instance=await WebAssembly.instantiate(mod,wasi.getImportObject());
process.exitCode=wasi.start(instance);
