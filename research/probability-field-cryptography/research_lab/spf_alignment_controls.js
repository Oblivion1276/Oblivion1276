// PFC-SPF-001 synthetic controls; Node.js, no dependencies.
function experiment(){
  const theta=1.17,c=Math.cos(theta),s=Math.sin(theta);
  const rotate=([x,y])=>[c*x-s*y,s*x+c*y];
  const shear=([x,y])=>[x+0.8*y,y*1.4];
  const points=Array.from({length:64},(_,i)=>[(i%8-3.5)/3.5,(Math.floor(i/8)-3.5)/3.5]);
  const train=points.filter((_,i)=>i%3===0),test=points.filter((_,i)=>i%3!==0);
  const norm=([x,y])=>Math.hypot(x,y);
  const diff=(a,b)=>a.map((v,i)=>v-b[i]);
  function fit(A,B){let u=0,v=0;for(let i=0;i<A.length;i++){const [x,y]=A[i],[a,b]=B[i];u+=x*a+y*b;v+=x*b-y*a;}const t=Math.atan2(v,u);return ([x,y])=>[Math.cos(t)*x-Math.sin(t)*y,Math.sin(t)*x+Math.cos(t)*y];}
  const rmse=(A,B)=>Math.sqrt(A.reduce((sum,a,i)=>sum+norm(diff(a,B[i]))**2,0)/A.length);
  const rotFit=fit(train,train.map(rotate)), shearFit=fit(train,train.map(shear));
  const maxDistanceError=Math.max(...points.flatMap(a=>points.map(b=>Math.abs(norm(diff(a,b))-norm(diff(rotate(a),rotate(b)))))));
  const attackerFit=fit([train[0]],[rotate(train[0])]);
  const drifted=test.map(p=>{const q=rotate(p);return [q[0]+0.15,q[1]];});
  const cleanError=rmse(test.map(rotFit),test.map(rotate));
  const driftError=rmse(test.map(rotFit),drifted);
  // Two labels have disjoint support; random-looking aliases do not hide class.
  let seed=20261209;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  let classCorrect=0,exactRecoverable=0;const originals=new Set(),aliases=new Set();
  for(let i=0;i<1024;i++){const label=i%2;const raw=2*i+label;const alias=label*128+Math.floor(rand()*128);originals.add(raw);aliases.add(alias);classCorrect+=Number(Math.floor(alias/128)===label);exactRecoverable+=Number(alias===raw);}
  const out={train:train.length,test:test.length,unaligned_rmse:rmse(test,test.map(rotate)),rotation_rmse:cleanError,shear_rotation_rmse:rmse(test.map(shearFit),test.map(shear)),max_pairwise_distance_error:maxDistanceError,one_anchor_known_rotation_rmse:rmse(test.map(attackerFit),test.map(rotate)),drift_rmse:driftError,drift_alarm_at_0_05:driftError>0.05,clean_alarm_at_0_05:cleanError>0.05,alias_trials:1024,class_recovery:classCorrect,unique_originals:originals.size,unique_aliases:aliases.size};
  if(!(out.rotation_rmse<1e-12&&out.shear_rotation_rmse>0.1&&out.one_anchor_known_rotation_rmse<1e-12&&out.max_pairwise_distance_error<1e-12&&out.drift_alarm_at_0_05&&!out.clean_alarm_at_0_05&&out.class_recovery===1024&&out.unique_aliases<out.unique_originals))throw Error("control failed");
  return out;
}
console.log(JSON.stringify(experiment(), null, 2));
