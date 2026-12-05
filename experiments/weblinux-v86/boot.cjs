const fs = require('node:fs');
const path=require('node:path');
const dir=process.argv[2];
const crypto = require('node:crypto');
const manifest = require('./assets.sha256.json');
for (const [name, hash] of Object.entries(manifest)) {
    const bytes = fs.readFileSync(path.join(dir, 'assets', name));
    if (crypto.createHash('sha256').update(bytes).digest('hex') !== hash) {
        throw new Error('Use the recorded source file for ' + name);
    }
}
const Module = require('node:module');
const v86Path = path.resolve(dir, 'assets/v86.js');
const runtime = new Module(v86Path, module);
runtime.filename = v86Path;
runtime.paths = Module._nodeModulePaths(path.dirname(v86Path));
runtime._compile(fs.readFileSync(v86Path, 'utf8'), v86Path);
const {V86} = runtime.exports;
function image(file) { const b=fs.readFileSync(path.join(dir,'assets',file)); return {buffer:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)}; }
const machine = new V86({wasm_path:path.resolve(dir,'assets/v86.wasm'),bios:image('seabios.bin'),vga_bios:image('vgabios.bin'),bzimage:image('buildroot-bzimage.bin'),memory_size:128<<20,vga_memory_size:8<<20,cmdline:'console=tty0 console=ttyS0 tsc=reliable random.trust_cpu=on quiet',autostart:true,disable_keyboard:true,disable_mouse:true,disable_speaker:true});
let log='';
machine.bus.register('serial0-output-byte',c=>{log+=String.fromCharCode(c);if(c===10) console.log(log.split('\n').at(-2));});
let timer=setInterval(()=>{if(/Linux [0-9]+\.[0-9]+/.test(log)){clearInterval(timer);machine.stop();process.exit(0);}machine.serial0_send('uname -sr\n');},2000);
setTimeout(()=>{console.log(log.slice(-1000));process.exit(1)},90000);
