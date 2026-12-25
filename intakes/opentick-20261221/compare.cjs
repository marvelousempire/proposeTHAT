// Run ONLY inside an approved isolated sandbox with the pinned upstream checkout.
// No LiveBackend, connect(), server, broker, network or timed ticker.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
if (process.argv.length !== 3) throw Error('Supply pinned OpenTick web/engine.js in approved sandbox');
const ot = require(path.resolve(process.argv[2]));
const f = JSON.parse(fs.readFileSync(path.join(__dirname,'fixtures.json'),'utf8'));
let failures = 0;
for (const c of f.cases) {
  try {
    if (c.closes) {
      const bars = c.closes.map((v,i)=>({t:i*60,o:v,h:v,l:v,c:v,v:1}));
      const method = c.id.split('-')[0];
      assert.deepEqual(ot[method](bars,c.period).map(x=>x.v),c.expected);
    } else if (c.id === 'gap-first-real-trade') {
      const bars = [{t:0,o:100,h:100,l:100,c:c.previous_close,v:1}];
      ot.ingestTick(bars,60,60,c.first_trade,1);
      assert.equal(bars[1].o,c.expected_open,'must retain the actual first trade as open');
    } else if (c.id === 'micro-dollar-exactness') {
      const n = ot.notional(Number(c.price_micro),Number(c.quantity_micro));
      assert.equal(BigInt(n).toString(),c.expected_notional_micro,'large integer precision');
    } else throw Error('Unrecognized fixture');
    console.log('PASS',c.id);
  } catch(e) { failures++; console.error('FAIL',c.id,e.message); }
}
console.log(f.cases.length-failures,'/',f.cases.length,'candidate checks');
process.exitCode = failures ? 1 : 0;
