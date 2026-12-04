import {createKernel,encodeSnapshot,decodeSnapshot} from './package/dist/node.mjs';
import {writeFile,readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
const report={package:'0.3.0-261202-b033dc7',complete:false,network:false,host_mounts:false};let vm;
try {
 vm=await createKernel({memoryMiB:128,worker:true,vsock:true});
 const opts={signal:AbortSignal.timeout(10000),maxBuffer:4096};
 await vm.exec('/bin/sh',['-c','printf retained-work-57 > /tmp/retained'],opts);
 const snap=await vm.snapshot({stop:true});await vm.exited;vm=null;
 const bytes=encodeSnapshot(snap), sha=createHash('sha256').update(bytes).digest('hex');
 await writeFile(new URL('./retained.snapshot',import.meta.url),bytes);report.snapshot_bytes=bytes.length;report.snapshot_sha256=sha;
 // Release the stopped worker's host memory before starting its restored copy.
 vm=await createKernel({restore:decodeSnapshot(await readFile(new URL('./retained.snapshot',import.meta.url))),worker:true,vsock:true});
 report.restored=await vm.exec('/bin/sh',['-c','cat /tmp/retained; test ! -e /sys/class/net/eth0'],{signal:AbortSignal.timeout(10000),maxBuffer:4096});
 const unchanged=createHash('sha256').update(await readFile(new URL('./retained.snapshot',import.meta.url))).digest('hex')===sha;report.master_unchanged=unchanged;
 const bad=decodeSnapshot(bytes);bad.fingerprint='wrong-kernel';
 try{await createKernel({restore:bad,worker:true,vsock:true});report.changed_kernel_refused=false;}catch(e){report.changed_kernel_refused=true;report.refusal=String(e);}
 vm.write('poweroff\n');report.shutdown=await Promise.race([vm.exited,new Promise((_,reject)=>setTimeout(()=>reject(Error('shutdown-timeout')),8000))]);vm=null;
 report.complete=report.restored.exitCode===0&&report.restored.stdout==='retained-work-57'&&unchanged&&report.changed_kernel_refused&&report.shutdown.code===0;
}catch(e){report.error=String(e);if(vm)await vm.stop();}
await writeFile(new URL('./snapshot-result.json',import.meta.url),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));process.exit(report.complete?0:1);
