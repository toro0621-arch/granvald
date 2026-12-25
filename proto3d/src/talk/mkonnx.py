import zipfile,pickle,numpy as np,onnx,io
from onnx import helper as H,TensorProto as T,numpy_helper as N
z=zipfile.ZipFile('anime6b.pth'); root=z.namelist()[0].split('/')[0]
class St: pass
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a:np.frombuffer(z.read(f'{root}/data/{st}'),np.float32)[off:off+int(np.prod(size))].reshape(size)
        if n=='OrderedDict':
            from collections import OrderedDict; return OrderedDict
        if n=='FloatStorage': return 'F'
        raise Exception((m,n))
    def persistent_load(s,p): assert p[1]=='F',p; return p[2]
d=U(io.BytesIO(z.read(root+'/data.pkl'))).load(); d=d.get('params_ema',d.get('params',d)); print(len(d),list(d)[:3])
init=[N.from_array(np.array(v),k) for k,v in d.items()]+[N.from_array(np.array(.2,np.float32),'p2'),N.from_array(np.array([1,1,2,2],np.float32),'sc')]
nd=[];c=[0]
def n(op,i,**a): c[0]+=1; o=f't{c[0]}'; nd.append(H.make_node(op,i,[o],**a)); return o
conv=lambda x,k:n('Conv',[x,k+'.weight',k+'.bias'],pads=[1]*4)
lr=lambda x:n('LeakyRelu',[x],alpha=.2)
def rdb(x,k):
    f=[x]
    for i in range(1,5): f.append(lr(conv(n('Concat',f,axis=1) if len(f)>1 else x,f'{k}.conv{i}')))
    return n('Add',[n('Mul',[conv(n('Concat',f,axis=1),k+'.conv5'),'p2']),x])
fe=conv('x','conv_first'); y=fe
for b in range(6):
    r=y
    for j in (1,2,3): r=rdb(r,f'body.{b}.rdb{j}')
    y=n('Add',[n('Mul',[r,'p2']),y])
y=n('Add',[conv(y,'conv_body'),fe])
up=lambda y:n('Resize',[y,'','sc'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor')
y=lr(conv(up(y),'conv_up1')); y=lr(conv(up(y),'conv_up2')); y=conv(lr(conv(y,'conv_hr')),'conv_last')
g=H.make_graph(nd,'g',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info(y,T.FLOAT,None)],init)
onnx.save(H.make_model(g,opset_imports=[H.make_opsetid('',13)],ir_version=8),'a6.onnx')
