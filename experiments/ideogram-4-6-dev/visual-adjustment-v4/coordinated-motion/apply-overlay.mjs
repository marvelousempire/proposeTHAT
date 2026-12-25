// Rebuild exact tested entry from a clean guarded-hinge archive extraction.
import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';import {fileURLToPath} from 'node:url';import {execFileSync} from 'node:child_process';
const root=path.resolve(process.argv[2]||'.'),here=path.dirname(fileURLToPath(import.meta.url));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const config=JSON.parse(fs.readFileSync(path.join(here,'overlay.json'),'utf8'));
if(hash(fs.readFileSync(path.join(root,'Start Here.html')))!==config.baseline_entry)throw Error('Use a fresh exact guarded-hinge archive');
const prepared=[];for(const e of config.edits){const f=path.join(root,e.path);let raw=fs.readFileSync(f,'utf8');if(hash(raw)!==e.before)throw Error('Source mismatch: '+e.path);for(const [a,b] of e.replacements){if(raw.split(a).length!==2)throw Error('Unexpected source: '+e.path);raw=raw.replace(a,()=>b);}raw+=e.suffix;if(hash(raw)!==e.after)throw Error('Result mismatch: '+e.path);prepared.push([f,raw]);}
for(const [p,digest] of Object.entries(config.additions)){const b=fs.readFileSync(path.join(here,path.basename(p)));if(hash(b)!==digest)throw Error('Overlay source mismatch: '+p);prepared.push([path.join(root,p),b]);}
for(const [p,b] of prepared)fs.writeFileSync(p,b);execFileSync(process.execPath,[path.join(root,'Engineering/build.mjs')],{stdio:'inherit'});if(hash(fs.readFileSync(path.join(root,'Start Here.html')))!==config.final_entry)throw Error('Entry mismatch');console.log('Exact tested entry reconstructed. Archive packaging not reproduced by this overlay.');
