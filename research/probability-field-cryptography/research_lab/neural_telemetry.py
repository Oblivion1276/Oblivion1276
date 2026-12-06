"""CPU-only authorized toy neural telemetry. No external model or input data."""
import argparse, hashlib, json, math, pathlib, time
import torch
from torch import nn

def run():
    torch.set_num_threads(1)
    torch.manual_seed(2026)
    model = nn.Sequential(nn.Linear(2,16), nn.Tanh(), nn.Linear(16,8), nn.Tanh(), nn.Linear(8,2))
    def samples(n):
        x = torch.rand(n,2)*2-1
        return x, (x[:,0]*x[:,1]>0).long()
    x,y = samples(1024); test, labels = samples(256)
    opt = torch.optim.Adam(model.parameters(), lr=.025)
    start=time.perf_counter()
    for _ in range(180):
        opt.zero_grad(); loss=nn.functional.cross_entropy(model(x),y); loss.backward(); opt.step()
    elapsed=time.perf_counter()-start
    model.eval(); acts=[]; handles=[]
    for i in (1,3,4):
        def capture(_module,_args,out,i=i):
            acts.append((i,out.detach().cpu().clone()))
        handles.append(model[i].register_forward_hook(capture))
    probe=torch.tensor([[.7,.6],[-.7,.6]])
    try:
        with torch.inference_mode(): logits=model(probe)
    finally:
        for h in handles: h.remove()
    assert len(acts)==3
    with torch.inference_mode(): accuracy=float((model(test).argmax(1)==labels).float().mean())
    weights=hashlib.sha256()
    for name,tensor in model.state_dict().items():
        weights.update(name.encode()+b'\0'); weights.update(tensor.detach().cpu().contiguous().numpy().tobytes())
    values=[probe[0].tolist()]+[a[0].tolist() for _,a in acts]
    other=[probe[1].tolist()]+[a[1].tolist() for _,a in acts]
    nodes=[]; edges=[]; observations=[]
    for layer,vs in enumerate(values):
        for j,v in enumerate(vs):
            phase=2*math.pi*j/len(vs)
            node_id=f'L{layer}:U{j}'
            nodes.append(dict(id=node_id,region=f'Layer {layer}',layer=layer,x=-.75+.5*layer,y=.55*math.cos(phase),z=.55*math.sin(phase),value=abs(v)/(1+abs(v)),anomaly=False))
            observations.append(dict(id=node_id,activation=v,comparison_activation=other[layer][j],source='input' if layer==0 else 'measured forward hook'))
            if layer:
                edges.extend([[f'L{layer-1}:U{k}',node_id] for k in range(len(values[layer-1]))])
    assert all(math.isfinite(n['value']) for n in nodes)
    assert len(nodes)==28 and len(edges)==176
    graph=dict(source='Measured CPU toy MLP; unsigned local observation',nodes=nodes,edges=edges)
    result=dict(torch_version=torch.__version__,parameters=sum(p.numel() for p in model.parameters()),train_samples=1024,test_samples=256,epochs=180,test_accuracy=accuracy,train_seconds=elapsed,checkpoint_fingerprint_sha256=weights.hexdigest(),predictions=logits.argmax(1).tolist(),units=len(nodes),edges=len(edges),observations=observations,notes='Fingerprint is local and unsigned; magnitude is not evidence of compromise. Edges describe dense connectivity, not causal importance.')
    return graph,result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path('.'));a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    g,r=run()
    for name,obj in [('measured_telemetry.json',g),('neural_results.json',r)]:
        (a.out/name).write_text(json.dumps(obj,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='observations'},indent=2))
