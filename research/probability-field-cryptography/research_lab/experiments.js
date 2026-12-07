/* PFC research controls. No production cryptography or trained-model security claims. */
function research(){
 const check=(v,m)=>{if(!v)throw Error(m)};let seed=4312;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)/16777216};
 const train=freeze=>{let a=1,b=0,c=0;for(let i=0;i<100;i++)for(const x of [-1,1]){const e=a+b*x+1;if(!freeze)a-=.05*e;b-=.05*e*x;c-=.1*(c*x-2*x)*x}return {anchor:a,context:b,skill:c,identityPass:[-1,1].filter(x=>a+b*x>0).length,skillError:Math.abs(c-2)}};
 const tn003={mutable:train(false),frozen:train(true),counterexample:{anchor:1,otherContribution:-2,output:-1}};check(tn003.frozen.identityPass===2&&tn003.mutable.identityPass===0,"anchor");
 const tn004={trials:256,cleanAccepted:0,approvedAccepted:0,faultsDetected:0,restored:0,missingReferenceAbstained:0};
 const audit=(c,e)=>e===null?{status:"unknown",diff:[]}:{status:c.some((v,i)=>v!==e[i])?"quarantine":"match",diff:c.flatMap((v,i)=>v!==e[i]?[i]:[])};
 for(let i=0;i<256;i++){const o=Array.from({length:32},()=>Math.floor(rand()*100)),e=o.slice();e[i%32]+=3;const c=e.slice();c[(i*7)%32]+=1;tn004.cleanAccepted+=+(audit(o,o).status==="match");tn004.approvedAccepted+=+(audit(e,e).status==="match");const a=audit(c,e);tn004.faultsDetected+=+(a.status==="quarantine");for(const j of a.diff)c[j]=e[j];tn004.restored+=+(audit(c,e).status==="match");tn004.missingReferenceAbstained+=+(audit(c,null).status==="unknown")}
 check(tn004.restored===256&&tn004.missingReferenceAbstained===256,"recovery");
 const sample=(y,shift=0)=>[(rand()-.5)*2+y*1.2+shift,(rand()-.5)*2+y*.4],mean=xs=>[0,1].map(i=>xs.reduce((s,x)=>s+x[i],0)/xs.length);
 const a=mean(Array.from({length:128},()=>sample(0))),b=mean(Array.from({length:128},()=>sample(1))),w=b.map((v,i)=>v-a[i]),mid=a.map((v,i)=>(v+b[i])/2);
 const evaluate=shift=>{let tp=0,tn=0,fp=0,fn=0;for(let i=0;i<256;i++){const y=i%2,x=sample(y,shift),p=w.reduce((s,v,j)=>s+v*(x[j]-mid[j]),0)>0;if(y&&p)tp++;else if(y)fn++;else if(p)fp++;else tn++}return {tp,tn,fp,fn}};
 const tn005={trainingSamples:256,weights:w,center:mid,heldOut:evaluate(0),shifted:evaluate(.8)};
 // Q8 signed integers 1,i,j,k. Integer threshold selector is intentionally noncryptographic.
 const tab=[[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]],mul=(a,b)=>Math.sign(a)*Math.sign(b)*tab[Math.abs(a)-1][Math.abs(b)-1],inv=a=>Math.abs(a)===1?a:-a,qs=[1,-1,2,-2,3,-3,4,-4],hol=(a,b,c,d)=>mul(mul(a,b),inv(mul(c,d))),trace=q=>Math.abs(q)===1?Math.sign(q):0;
 let gaugeChecks=0;for(const v of [2,3])for(const s of qs)for(const a of qs)for(const b of qs)for(const d of qs){const e=[2,v,v,2],g=(u,l,r)=>mul(mul(l,u),inv(r));check(trace(hol(...e))===trace(hol(g(e[0],s,a),g(e[1],a,d),g(e[2],s,b),g(e[3],b,d))),"gauge");gaugeChecks++}
 const mod=(v,m)=>((v%m)+m)%m,field=(u,t,k)=>{const v=(u+t)%2?3:2,q=1-trace(hol(2,v,v,2));return +(mod(u*u+13*t+17*k+7*u*k,256)<128+32*q)};
 const f=(x,t,k)=>mod(x*x+(t+1)*x+k+3*field(x,t,k),16),g=(h,t,k)=>mod(h*h+3*h+t+Math.floor(k/16)+5*field(h,t,k),16);
 const forward=([x,h,t],k)=>{h=mod(h+f(x,t,k),16);x=mod(x+g(h,t,k),16);return [x,h,(t+1)%4]},backward=([x,h,t],k)=>{t=mod(t-1,4);x=mod(x-g(h,t,k),16);h=mod(h-f(x,t,k),16);return [x,h,t]};
 const idx=([x,h,t])=>(x*16+h)*4+t,states=Array.from({length:1024},(_,i)=>[i>>6,(i>>2)&15,i&3]),run=(s,k)=>{for(let j=0;j<7;j++)s=forward(s,k);return s};
 let roundTrips=0,clockInvariant=0;for(const k of [0,1,37,173,255]){const seen=new Set();for(const s of states){let z=run(s,k);seen.add(idx(z));clockInvariant+=+(z[2]===(s[2]+7)%4);for(let j=0;j<7;j++)z=backward(z,k);check(idx(z)===idx(s),"inverse");roundTrips++}check(seen.size===1024,"permutation")}
 const hist=new Map();for(const s of states.filter(s=>s[2]===0)){const a=run(s,173),b=run([(s[0]+1)%16,s[1],s[2]],173),d=mod(b[0]-a[0],16)*16+mod(b[1]-a[1],16);hist.set(d,(hist.get(d)||0)+1)}
 const v=states.map((_,i)=>Math.sin(i+1)),norm=x=>x.reduce((s,y)=>s+y*y,0),scale=Math.sqrt(norm(v));for(let i=0;i<v.length;i++)v[i]/=scale;const image=new Array(1024),recovered=new Array(1024);for(const s of states)image[idx(run(s,173))]=v[idx(s)];for(const s of states)recovered[idx(s)]=image[idx(run(s,173))];
 const pfc={gaugeChecks,roundTrips,clockInvariant,differentialMax:Math.max(...hist.values()),differentialSamples:256,differentialDistinct:hist.size,normError:Math.abs(norm(image)-1),amplitudeRecoveryError:Math.max(...v.map((x,i)=>Math.abs(x-recovered[i])))};
 return {tn003,tn004,tn005,pfc}
}
if(typeof module!=='undefined'&&require.main===module) console.log(JSON.stringify(research(),null,2));
