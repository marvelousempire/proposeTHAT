import {createKernel} from './package/dist/node.mjs';
import {writeFile} from 'node:fs/promises';
const results={package:'0.3.0-261202-b033dc7',network:false,host_mounts:false,devices:false,complete:false};
let vm;const start=performance.now();
try {
 vm=await createKernel({memoryMiB:256,worker:true,vsock:true});
 results.boot_ms=performance.now()-start;
 for(const [name,script] of [['identity','uname -s; uname -m'],['work','printf 57 > /tmp/proof; cat /tmp/proof'],['boundary','test ! -e /Users/averygoodman; test ! -e /private/tmp/colibri-private-sentinel; test ! -e /sys/class/net/eth0']]) {
  const t=performance.now();const r=await vm.exec('/bin/sh',['-c',script],{signal:AbortSignal.timeout(10000),maxBuffer:4096});results[name]={...r,wall_ms:performance.now()-t};
 }
 vm.write('poweroff\n');results.shutdown=await Promise.race([vm.exited,new Promise((_,reject)=>setTimeout(()=>reject(Error('shutdown-timeout')),8000))]);
 results.complete=Object.values(results).filter(x=>x&&typeof x==='object'&&'exitCode'in x).every(x=>x.exitCode===0);
} catch(e){results.error=String(e);if(vm)await vm.stop();}
await writeFile(new URL('./smoke-result.json',import.meta.url),JSON.stringify(results,null,2)+'\n');console.log(JSON.stringify(results));process.exit(results.complete?0:1);
