// PFC-004B: deterministic benign integer-vector recovery control.
// Run: node true_name_experiment.mjs. No trained model, cryptography or hardware.
import assert from 'node:assert/strict';
const n=64,trials=256;
let seed=1729;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;};
const indices=(count)=>{const s=new Set();while(s.size<count)s.add(rnd()%n);return s;};
const diff=(a,b)=>a.flatMap((v,i)=>v!==b[i]?[i]:[]);
let exact=0,repaired=0,staleLoss=0,cleanPass=0,anchorMiss=0,overlap=0;
for(let t=0;t<trials;t++){
  const base=Array.from({length:n},()=>rnd()%201-100);
  const expected=base.slice(),approved=indices(8);
  for(const i of approved)expected[i]+=1+rnd()%7;
  const candidate=expected.slice(),faults=indices(3);
  for(const i of faults)candidate[i]+=1+rnd()%7;
  const changed=diff(candidate,expected);
  exact+=Number(changed.length===3&&changed.every(i=>faults.has(i)));
  const restored=candidate.slice();
  for(const i of changed)restored[i]=expected[i];
  repaired+=Number(diff(restored,expected).length===0);
  staleLoss+=Number(diff(base,expected).length>0);
  cleanPass+=Number(diff(expected.slice(),expected).length===0);
  anchorMiss+=Number(candidate[0]===expected[0]);
  overlap+=Number([...faults].some(i=>approved.has(i)));
}
const result={trials,exact,repaired,staleLoss,cleanPass,anchorMiss,overlap};
assert.deepEqual(result,{trials:256,exact:256,repaired:256,staleLoss:256,cleanPass:256,anchorMiss:239,overlap:83});
const contraction=Array.from({length:6},(_,t)=>10*0.5**t);
assert.equal(contraction.at(-1),0.3125);
assert.equal(1+0,1);assert.equal(1-2,-1);
console.log(JSON.stringify({ ...result,contraction, fixedAnchorCounterexample:{anchor:1,originalOutput:1,modifiedOutput:-1}},null,2));
