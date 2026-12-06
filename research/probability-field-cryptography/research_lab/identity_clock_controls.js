/* MIT; research controls only. */
function control(){
  // Identity claims are assumed to have been independently verified before this pure policy stage.
  // No digital signature implementation; fail closed on unknown/invalid claims.
  function decide(claims,request){
    if(!claims.length||claims.some(c=>!c.verified))return "unverified";
    const relevant=claims.filter(c=>c.scope.includes(request));
    if(!relevant.length)return "no-authority";
    if(new Set(relevant.map(c=>c.id)).size!==relevant.length)return "duplicate-identity";
    const allow=relevant.some(c=>c.allow.includes(request)),deny=relevant.some(c=>c.deny.includes(request));
    if(allow&&deny)return "conflict";
    return deny?"deny":allow?"allow":"no-authority";
  }
  const a={id:"research",verified:true,scope:["read","publish"],allow:["read","publish"],deny:[]};
  const b={id:"guardian",verified:true,scope:["publish"],allow:[],deny:["publish"]};
  const c={id:"archive",verified:true,scope:["read"],allow:["read"],deny:[]};
  const cases=[
    ["scoped plurality", [a,b],"read","allow"],
    ["contradictory authority",[a,b],"publish","conflict"],
    ["compatible overlapping identities",[a,c],"read","allow"],
    ["unverified name",[a,{...b,verified:false}],"publish","unverified"],
    ["duplicate identity",[a,a],"read","duplicate-identity"],
    ["no applicable authority",[a,b],"delete","no-authority"],
    ["explicit denial",[b],"publish","deny"],
    ["empty identity set",[],"read","unverified"]
  ];
  const outcomes=cases.map(([name,claims,request,expected])=>({name,expected,actual:decide(claims,request)}));
  if(outcomes.some(c=>c.actual!==c.expected))throw Error("policy control");
  // PFC-005A: public schedule, secret state (x,h). Toy only, same Q8 loop trace q=0 or 2.
  const mod=(x,m)=>((x%m)+m)%m, q=(u,t)=>2*((u+t)%2);
  const selector=(u,t,k)=>+(mod(u*u+13*t+17*k+7*u*k,256)<128+32*q(u,t));
  const F=(x,t,k)=>mod(x*x+(t+1)*x+k+3*selector(x,t,k),16);
  const G=(h,t,k)=>mod(h*h+3*h+t+Math.floor(k/16)+5*selector(h,t,k),16);
  const step=([x,h],t,k)=>{h=mod(h+F(x,t,k),16);return [mod(x+G(h,t,k),16),h]};
  const undo=([x,h],t,k)=>{x=mod(x-G(h,t,k),16);return [x,mod(h-F(x,t,k),16)]};
  const clock=(start,i)=>(start+i)%4;
  const enc=(s,k,start)=>{for(let i=0;i<7;i++)s=step(s,clock(start,i),k);return s};
  const dec=(s,k,start)=>{for(let i=6;i>=0;i--)s=undo(s,clock(start,i),k);return s};
  const idx=([x,h])=>16*x+h,states=Array.from({length:256},(_,i)=>[i>>4,i&15]);
  let roundTrips=0,distinctContexts=0,wrongClockMatches=0,wrongClockTests=0;
  for(const k of [0,1,37,173,255])for(let start=0;start<4;start++){
    const image=new Set();
    for(const s of states){const out=enc(s,k,start);image.add(idx(out));if(idx(dec(out,k,start))!==idx(s))throw Error("roundtrip");roundTrips++;
      for(let w=0;w<4;w++)if(w!==start){wrongClockMatches+=+(idx(dec(out,k,w))===idx(s));wrongClockTests++}}
    if(image.size!==256)throw Error("permutation");distinctContexts++;
  }
  return {identity:{passed:outcomes.length,cases:outcomes},pfc:{roundTrips,distinctContexts,statesPerContext:256,wrongClockMatches,wrongClockTests,notes:"Wrong schedule can sometimes recover the same plaintext; correctness is not authentication. Tiny keys and selector remain insecure."}};
}
if(typeof module!=='undefined'&&require.main===module) console.log(JSON.stringify(control(),null,2));
