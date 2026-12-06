"""CPU toy continual learning: canonical context, roles, EWC. Not an LLM defense."""
import json, torch
from torch import nn
from copy import deepcopy
from pathlib import Path

torch.set_num_threads(1)

def run(seed):
    torch.manual_seed(seed)
    def data(n, role, contextual=True):
        x=torch.rand(n,2)*2-1
        y=(x[:,0]+.4*x[:,1]>0).long() ^ int(role==1)
        if contextual: x=torch.cat((x,torch.full((n,1),float(role))),1)
        return x,y
    train=[data(512,r) for r in (0,1)]
    test=[data(1024,r) for r in (0,1)]
    model=nn.Sequential(nn.Linear(3,12),nn.Tanh(),nn.Linear(12,2))
    def fit(m, xy, epochs, ref=None, fisher=None, lam=0, freeze=False):
        for p in m[0].parameters(): p.requires_grad_(not freeze)
        opt=torch.optim.SGD(filter(lambda p:p.requires_grad,m.parameters()),lr=.15)
        for _ in range(epochs):
            opt.zero_grad(); loss=nn.functional.cross_entropy(m(xy[0]),xy[1])
            if ref is not None: loss=loss+lam/2*sum((f*(p-r).square()).sum() for p,r,f in zip(m.parameters(),ref,fisher))
            loss.backward();opt.step()
    def acc(m):
        with torch.no_grad(): return [float((m(x).argmax(1)==y).float().mean()) for x,y in test]
    fit(model,train[0],160)
    initial=acc(model)[0]; ref=[p.detach().clone() for p in model.parameters()]; fisher=[torch.zeros_like(p) for p in model.parameters()]
    # Empirical diagonal Fisher on canonical training examples, observed labels.
    for x,y in zip(train[0][0][:128],train[0][1][:128]):
        grads=torch.autograd.grad(nn.functional.cross_entropy(model(x[None]),y[None]),tuple(model.parameters()))
        for f,g in zip(fisher,grads): f.add_(g.detach().square()/128)
    out={}
    for name,lam,freeze in [('naive',0,False),('freeze_hidden',0,True),('ewc_10',10,False),('ewc_100',100,False),('ewc_1000',1000,False)]:
        m=deepcopy(model);fit(m,train[1],160,ref if lam else None,fisher,lam,freeze);out[name]=acc(m)
    m=deepcopy(model)
    fit(m,(torch.cat((train[0][0][:128],train[1][0])),torch.cat((train[0][1][:128],train[1][1]))),160)
    out['replay_128']=acc(m)
    # Independent role head, frozen canonical model; role context is externally selected.
    head=nn.Linear(12,2)
    with torch.no_grad():
        role_x=train[1][0].clone(); role_x[:,2]=0; features=model[1](model[0](role_x))
        test_x=test[1][0].clone(); test_x[:,2]=0; test_features=model[1](model[0](test_x))
    opt=torch.optim.SGD(head.parameters(),lr=.15)
    for _ in range(160):
        opt.zero_grad(); loss=nn.functional.cross_entropy(head(features),train[1][1]);loss.backward();opt.step()
    with torch.no_grad():out['separate_head']=[acc(model)[0],float((head(test_features).argmax(1)==test[1][1]).float().mean())]
    # Role context is necessary: contradictory targets for the exact same input cannot both be correct.
    return {'seed':seed,'canonical_before':initial,'after':out}

if __name__=='__main__':
    runs=[run(s) for s in range(5)]
    avg=lambda a:sum(a)/len(a)
    summary={k:{'canonical':avg([r['after'][k][0] for r in runs]),'role':avg([r['after'][k][1] for r in runs])} for k in runs[0]['after']}
    results={'torch':torch.__version__,'seeds':runs,'canonical_before_mean':avg([r['canonical_before'] for r in runs]),'mean':summary,'notes':'Synthetic binary tasks with context; no model identity or security guarantee. EWC empirical diagonal Fisher; no hyperparameter selection on held-out tests.'}
    print(json.dumps(results,indent=2));Path(__file__).with_name('ewc_results.json').write_text(json.dumps(results,indent=2)+'\n')
