import numpy as np, json, struct, sys
D='/tmp/mh/makehuman/makehuman/data/'
SEX=sys.argv[1] if len(sys.argv)>1 else 'male'
V=[];F={};g=None
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '):g=l.split()[1]
    elif l.startswith('f '):F.setdefault(g,[]).append([int(p.split('/')[0])-1 for p in l.split()[1:]])
V=np.array(V)
def tgt(n,w,d='macrodetails/'):
    for l in open(D+'targets/'+d+n+'.target'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();V[int(a[0])]+=w*np.array([float(x) for x in a[1:4]])
tgt(f'caucasian-{SEX}-young',1)
FEM=SEX=='female';m=.30 if FEM else .55
tgt(f'universal-{SEX}-young-averagemuscle-averageweight',1-m);tgt(f'universal-{SEX}-young-maxmuscle-averageweight',m)
tgt(f'proportions/{SEX}-young-averagemuscle-averageweight-idealproportions',.8)
tgt('mouth-corner-puller',.55,'expression/units/caucasian/')
for s in 'lr':tgt(s+'-eye-scale-incr',.6,'eyes/')
sk=json.load(open(D+'rigs/default.mhskel'));W=json.load(open(D+'rigs/default_weights.mhw'))['weights']
J=lambda n:V[sk['joints'][n]].mean(0)
bh=lambda b:J(sk['bones'][b]['head']);bt=lambda b:J(sk['bones'][b]['tail'])
B=(['tail'] if FEM else [])+['hips','spine','chest','neck','head']+[p+s for s in 'LR' for p in ['clav','uarm','farm','hand','fing','thigh','shin','foot','toe']]
def mp(b):
    s=b[-1] if b[-2:] in('.L','.R') else ''
    b0=b[:-2] if s else b
    if b0 in('root','pelvis','spine05'):return 'hips'
    if b0 in('spine04','spine03'):return 'spine'
    if b0 in('spine02','spine01','breast'):return 'chest'
    if b0.startswith('neck'):return 'neck'
    if b0.startswith('finger') and b0[6]!='1':return 'fing'+s
    for k,v in dict(clavicle='clav',shoulder='clav',upperarm='uarm',lowerarm='farm',wrist='hand',finger='hand',metacarpal='hand',upperleg='thigh',lowerleg='shin',foot='foot',toe='toe').items():
        if b0.startswith(k):return v+s
    return 'head'
w=np.zeros((len(V),len(B)))
for b,l in W.items():
    i=B.index(mp(b))
    for v,x in l:w[v,i]+=x
w/=np.maximum(w.sum(1,keepdims=True),1e-9)
body=np.unique(np.concatenate([np.array(f) for f in F['body']]))
y0=V[body,1].min()
S=.1;ARM=(2.4923,2.6246)
jp={'hips':bh('root'),'spine':bh('spine04'),'chest':bh('spine02'),'neck':bh('neck01'),'head':bh('head')}
for s in 'LR':
    jp.update({'clav'+s:bh('clavicle.'+s),'uarm'+s:bh('upperarm01.'+s),'farm'+s:bh('lowerarm01.'+s),'hand'+s:bh('wrist.'+s),'thigh'+s:bh('upperleg01.'+s),'shin'+s:bh('lowerleg01.'+s),'foot'+s:bh('foot.'+s),'toe'+s:bh('toe1-1.'+s)})
    jp['fing'+s]=(bh('finger2-1.'+s)+bh('finger5-1.'+s))/2;jp['tip'+s]=bh('finger3-1.'+s);jp['kn2'+s]=bh('finger2-1.'+s);jp['kn5'+s]=bh('finger5-1.'+s)
if FEM:  # mismas medidas de brazos y piernas que el hombre
    eyeV=V[np.unique(np.concatenate(F['helper-l-eye']))].mean(0)
    k0=4.679/np.linalg.norm(jp['thighL']-jp['uarmL'])
    sh=np.array([0,1.27,-.04])-jp['thighL']*[0,1,1]*k0
    V[:]=V*k0+sh;jp={k:v*k0+sh for k,v in jp.items()};eyeV=eyeV*k0+sh
    LEN={'thigh':4.327,'shin':4.456,'uarm':2.5037,'farm':2.6132};N0=dict(jp);off={x:np.zeros(3) for x in B};ax={}
    LEN['uarm'],LEN['farm']=ARM
    def st(b0,e,L):
        d=N0[e]-N0[b0];l=np.linalg.norm(d);ax[b0]=(d/l,l,L-l);return d/l*(L-l)
    for s in 'LR':
        off['shin'+s]=st('thigh'+s,'shin'+s,LEN['thigh']);off['foot'+s]=off['shin'+s]+st('shin'+s,'foot'+s,LEN['shin']);off['toe'+s]=off['foot'+s]
        off['farm'+s]=st('uarm'+s,'farm'+s,LEN['uarm']);off['hand'+s]=off['farm'+s]+st('farm'+s,'hand'+s,LEN['farm']);off['fing'+s]=off['hand'+s]
    up=8.22-eyeV[1];fw=1.25-eyeV[2];ax['neck']=(np.array([0,1.,0]),N0['head'][1]-N0['neck'][1],up);off['head']=np.array([0,up,fw]);off['tail']=off['head']
    D=np.zeros_like(V)
    for i_,x in enumerate(B):
        o=np.repeat(off[x][None],len(V),0)
        if x in ax:
            d,l,dl=ax[x];o=o+np.clip((V-N0[x])@d/l,0,1)[:,None]*(d*dl if x!='neck' else off['head'])
        D+=w[:,i_:i_+1]*o
    V+=D
    for k in list(jp):
        g={'tip':'fing','kn2':'fing','kn5':'fing'}.get(k[:3]);x=g+k[-1] if g else k
        jp[k]=N0[k]+off.get(x,0)
    y0=V[body,1].min();print('mujer: k',k0,'cuello +',up,'alto',V[body,1].max()-y0)
    print({k:np.round(jp[k],2).tolist() for k in('chest','neck','head','clavL','uarmL','thighL','footL')},'ojo',V[np.unique(np.concatenate(F['helper-l-eye']))].mean(0))
def adj(faces):
    e=set()
    for f in faces:
        for a,b in zip(f,f[1:]+f[:1]):e.add((a,b));e.add((b,a))
    e=np.array(list(e));return e
def smooth(P,faces,mask,it):
    e=adj(faces);P=P.copy()
    n=np.bincount(e[:,0],minlength=len(P)).astype(float);n[n==0]=1
    for _ in range(it):
        A=np.zeros_like(P);np.add.at(A,e[:,0],P[e[:,1]]);A/=n[:,None]
        P[mask]=.5*P[mask]+.5*A[mask]
    return P
def normals(P,faces):
    N=np.zeros_like(P)
    for f in faces:
        n=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])
        if len(f)==4:n=n+np.cross(P[f[2]]-P[f[0]],P[f[3]]-P[f[0]])
        N[f]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def tri(fs):
    o=[]
    for f in fs:
        o.append([f[0],f[1],f[2]])
        if len(f)==4:o.append([f[0],f[2],f[3]])
    return o
def clip(P,WW,T,val):  # keep val>=0
    P=list(P);WW=list(WW);val=list(val);out=[];c={}
    def cut(a,b):
        k=(min(a,b),max(a,b))
        if k not in c:
            t=val[a]/(val[a]-val[b]);P.append(P[a]+(P[b]-P[a])*t);WW.append(WW[a]+(WW[b]-WW[a])*t);val.append(0.);c[k]=len(P)-1
        return c[k]
    for t in T:
        s=[val[i]>=0 for i in t]
        if all(s):out.append(t);continue
        if not any(s):continue
        poly=[]
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if s[i]:poly.append(a)
            if s[i]!=s[(i+1)%3]:poly.append(cut(a,b))
        for i in range(1,len(poly)-1):out.append([poly[0],poly[i],poly[i+1]])
    return np.array(P),np.array(WW),out
def along(P,a,b):
    a,b=jp[a],jp[b];d=b-a;return (P-a)@d/(d@d)
arm=lambda s:w[:,[B.index(x+s) for x in('uarm','farm','hand','fing')]].sum(1)
leg=lambda s:w[:,[B.index(x+s) for x in('thigh','shin','foot','toe')]].sum(1)
parts={}
def put(name,P,WW,T):
    u,inv=np.unique(np.array(T),return_inverse=True);parts[name]=(P[u],WW[u],inv.reshape(-1,3))
# --- ropa a partir de la malla lisa que acompaña al cuerpo
tf=F['helper-tights'];tv=np.zeros(len(V),bool);tv[np.unique(np.concatenate(tf))]=True
if __name__=='__main__':
    print('body v',len(body),'tights',tv.sum(),'alto',V[body,1].max()-y0)
    for k in('helper-tights','helper-hair','body'):
        q=np.unique(np.concatenate(F[k]));print(k,V[q].min(0),V[q].max(0),len(F[k]))
    for k,v in jp.items():print(k,v.round(2))
    print('no weight',(w.sum(1)<.5).sum())
ar=arm('L')+arm('R')
def armval(P,WW,cut,k=('uarm','farm')):  # >=0 del lado del hombro
    v=np.full(len(P),9.)
    for s in 'LR':
        i=[B.index(x+s) for x in('uarm','farm','hand','fing')];m=WW[:,i].sum(1)>.25
        v[m]=cut-along(P[m],k[0]+s,k[1]+s)
    return v
def legval(P,WW,cut):
    v=np.full(len(P),9.)
    for s in 'LR':
        sg=1 if s=='L' else -1
        m=(P[:,1]<jp['thighL'][1]-.6)&(P[:,0]*sg>0);v[m]=cut-along(P[m],'thigh'+s,'shin'+s)
    return v
TT=tri(tf);all_t=np.ones(len(V),bool)
SM=smooth(V,tf,tv,6);wt=smooth(w,tf,tv,8)
tn=normals(SM,tf)
neckv=lambda P:(6.68-(P[:,2]-.2)*.36+np.abs(P[:,0])*.10)-P[:,1]
def cloth(off):return SM+tn*(off*np.clip(.35+neckv(SM)/.9,.35,1))[:,None]
HEM=1.05
neckv=lambda P:(6.68-(P[:,2]-.2)*.36+np.abs(P[:,0])*.10)-P[:,1]
P=cloth(.17);P2,W2,T=clip(P,wt,TT,armval(P,w,.10 if FEM else .62))
P2,W2,T=clip(P2,W2,T,P2[:,1]-HEM);P2,W2,T=clip(P2,W2,T,neckv(P2));put('shirt',P2,W2,T)
P=cloth(.11);P2,W2,T=clip(P,wt,TT,2.1-P[:,1]);P2,W2,T=clip(P2,W2,T,legval(P2,W2,1.62 if FEM else .62))
hm=(W2[:,[B.index(x+s) for x in('farm','hand','fing')for s in 'LR']].sum(1)<.2)*1.-.5
T=[t for t in T if all(hm[i]>0 for i in t)]
# el short se abre un poco hacia abajo
put('shorts',P2,W2,T)
# medias y zapatillas
foot=SM.copy();fm=tv&(V[:,1]<-6.0);foot=smooth(foot,tf,fm&(V[:,1]<-7.0),10);fn=normals(foot,tf)
k=np.clip((-6.6-V[:,1])/.5,0,1)[:,None];P=foot+fn*(.06+.16*k)
P2,W2,T=clip(P,wt,TT,-6.45-P[:,1]);put('sock',P2,W2,T)
P2,W2,T=clip(P+fn*.05,wt,TT,-7.0-P[:,1]-.12*(P[:,2]-.3));lo=P2[:,1].min();put('shoe',P2,W2,T)
G=lo-.10
# suela: contorno aplastado
q=P+fn*.12;P2,W2,T=clip(q,wt,TT,-7.86-q[:,1]);P2[:,1]=np.maximum(P2[:,1],G);put('sole',P2,W2,T)
# piel: sacar lo que tapa la ropa
bf=F['body'];BT=tri(bf);P=V.copy()
a=armval(P,w,-.02 if FEM else .50);l=legval(P,w,1.52 if FEM else .54)
inside=(a>0)&(P[:,1]<6.05)&(ar<2)&(l>0)
inside|=P[:,1]<-7.15
T=[t for t in BT if not all(inside[i] for i in t)];put('skin',P,w,T)
def sub(P,WW,T):
    P=list(P);WW=list(WW);c={};o=[]
    def md(a,b):
        k=(min(a,b),max(a,b))
        if k not in c:P.append((P[a]+P[b])/2);WW.append((WW[a]+WW[b])/2);c[k]=len(P)-1
        return c[k]
    for a,b,d in T:
        x,y,z=md(a,b),md(b,d),md(d,a);o+=[[a,x,z],[x,b,y],[z,y,d],[x,y,z]]
    return np.array(P),np.array(WW),o
# pelo
hd=B.index('head')
from scipy.spatial import cKDTree
sm=smooth(V,bf,(V[:,1]>7.2)&(w[:,hd]>.5),4);sn=normals(sm,bf)
ear=np.exp(-((V[:,2]-.35)/.35)**2)*np.clip((8.75-V[:,1])/.3,0,1)*(np.abs(V[:,0])>.55)
def hv(P):
    side=np.clip((np.abs(P[:,0])-.45)/.2,0,1)
    return P[:,1]-(7.62+(P[:,2]+.55)*.62)-.08*np.cos(P[:,0]*9)*np.clip(P[:,2],0,1)+.42*side*np.exp(-((P[:,2]-.72)/.17)**2)
ok=(w[:,hd]>.5)&(V[:,1]>7.2);bfh=[f for f in bf if all(ok[j] for j in f)]
hvv=hv(V)-.28*ear;Th=tri(bfh);WH=np.zeros((1,len(B)));WH[0,hd]=1
def cap(off):  # base pegada a la cabeza
    th=np.clip(hvv/.45,0,1);th=th*th*(3-2*th)
    topw=np.clip((V[:,1]-8.35)/.6,0,1)
    P=V+(sm-V)*(th*(1-ear))[:,None]+sn*((.025+th*(off[0]+(off[1]-off[0])*topw))*(1-.75*ear))[:,None]
    P,Wx,T=sub(P,np.c_[w,hvv],Th);P,W2,T=clip(P,Wx[:,:-1],T,Wx[:,-1]);u,inv=np.unique(np.array(T),return_inverse=True)
    return P[u],inv.reshape(-1,3)
sc=np.where(ok&(hvv>-.3)&(ear<.3))[0];kd=cKDTree(sm[sc])
def surf(p):
    d,i=kd.query(p,8);k=1/(d+.05)**2;k/=k.sum();n=k@sn[sc[i]];n/=np.linalg.norm(n);q=k@sm[sc[i]]
    return p-n*((p-q)@n),n
def roots(n,cond,seed,mind):
    r=np.random.default_rng(seed);fa=np.array([t for t in Th if min(hvv[t])>0.02]);A=np.linalg.norm(np.cross(sm[fa[:,1]]-sm[fa[:,0]],sm[fa[:,2]]-sm[fa[:,0]]),axis=1);o=[]
    for f in r.choice(len(fa),40*n,p=A/A.sum()):
        a,b_=r.random(2)
        if a+b_>1:a,b_=1-a,1-b_
        p=sm[fa[f][0]]*(1-a-b_)+sm[fa[f][1]]*a+sm[fa[f][2]]*b_
        if cond(p) and all(np.linalg.norm(p-q)>mind for q in o):o.append(p)
        if len(o)>=n:break
    return o
def lock(p,flow,L,wd,lift,seg=6,thick=.55):  # un mechón que se afina en la punta
    L=L*np.clip((p[1]-8.5)/.45,.4,1);P=[];T=[];q,n=surf(p);NS=6
    for k in range(seg+1):
        s_=k/seg;f=flow(q,n);f=f-n*(f@n);f/=np.linalg.norm(f)+1e-9;x=np.cross(n,f)
        c=q+n*lift(s_);r=wd*(np.sin(np.pi*(.22+.78*s_))**.8 if s_<1 else .02)
        for a in range(NS):
            an=2*np.pi*a/NS;P.append(c+x*np.cos(an)*r+n*np.sin(an)*r*thick)
        if k<seg:q,n=surf(q+f*L/seg)
    for k in range(seg):
        for a in range(NS):
            i0=k*NS+a;i1=k*NS+(a+1)%NS;T+=[[i0,i0+NS,i1],[i1,i0+NS,i1+NS]]
    return np.array(P),np.array(T)
def style(name,items):
    P=[];T=[];o=0
    for p,t in items:P.append(p);T.append(t+o);o+=len(p)
    P=np.vstack(P);put('hair_'+name,P,np.repeat(WH,len(P),0),np.vstack(T))
rg=np.random.default_rng(5)
U=lambda a,b_:rg.uniform(a,b_)
def curl(p,r):
    q,n=surf(p);a=np.cross(n,[0,1,.3]);a/=np.linalg.norm(a);b_=np.cross(n,a);P=[];T=[];N1,N2=8,5;ph=U(0,6.28);tl=n+a*U(-.6,.6)+b_*U(-.6,.6);tl/=np.linalg.norm(tl);a=np.cross(tl,b_);a/=np.linalg.norm(a);b2=np.cross(tl,a);c=q+n*(r*.75+.05)
    for i in range(N1):
        t=2*np.pi*i/N1+ph;d=a*np.cos(t)+b2*np.sin(t)
        for k in range(N2):
            u=2*np.pi*k/N2;P.append(c+d*(r*.62+r*.5*np.cos(u))+tl*r*.5*np.sin(u))
    for i in range(N1):
        for k in range(N2):
            A,B_,C,D_=i*N2+k,((i+1)%N1)*N2+k,i*N2+(k+1)%N2,((i+1)%N1)*N2+(k+1)%N2;T+=[[A,B_,C],[C,B_,D_]]
    T=np.array(T);P=np.array(P);v=P[T[0]];nn=np.cross(v[1]-v[0],v[2]-v[0]);
    if nn@(v.mean(0)-(c+(lambda e:e-tl*(e@tl))(v.mean(0)-c)/max(1e-6,np.linalg.norm(v.mean(0)-c))*r*.62))<0:T=T[:,::-1]
    return P,T
if FEM:exec(open('hair_f.py').read())
else:
    isT=lambda p:p[1]>8.78-.1*max(0,-p[2]) and abs(p[0])<.72
    # 1) corto con mechones hacia adelante y un poco parado al frente
    it=[cap((.07,.16))]
    for p in roots(120,isT,1,.155):
        j=U(-.45,.45);fr=np.clip((p[2]-.7)/.6,0,1);up=.16+.10*U(0,1)
        it.append(lock(p,lambda q,n,j=j,fr=fr:np.array([j*(1-.5*fr)+.10,.15,1.-.45*fr]),U(.42,.6)*(1-.42*fr),U(.105,.14),lambda s,up=up,fr=fr:up*(.7+.5*s)+fr*.24*s**1.3))
    style('corto',it)
    # 2) peinado al costado, con raya
    it=[cap((.08,.17))];px=.42
    for p in roots(150,lambda p:p[1]>8.72,2,.13):
        sd=-1 if p[0]<px else 1;fr=np.clip((p[2]-.6)/.6,0,1)
        it.append(lock(p,lambda q,n,sd=sd,j=U(-.15,.15),fr=fr:np.array([sd*1.,.3,-.6+j+.15*fr]),U(.5,.68) if sd<0 else .3,U(.11,.15),lambda s,u=U(.15,.2),fr=fr,sd=sd:u+(.20*fr+.08)*np.sin(np.pi*min(1,s*1.0))*(sd<0)))
    style('costado',it)
    # 3) rulos
    it=[cap((.10,.16))]
    for p in roots(135,lambda p:p[1]>8.52,3,.165):it.append(curl(p,U(.15,.20)))
    style('rulos',it)
    # 4) rapado
    style('rapado',[cap((.03,.05))])
# ojos
for s in 'lr':
    f=F[f'helper-{s}-eye'];put('eye'+s,V,w,tri(f))
# cejas
bn=normals(V,bf);ey=np.array([V[np.unique(np.concatenate(F[f'helper-{s}-eye']))].mean(0) for s in 'lr'])
print('ojos',ey)
def brow(P):
    x=np.abs(P[:,0])-abs(ey[0][0]);yc=ey[0][1]+.33-.16*(x-.05)**2*2
    return np.minimum((.042*(1-.62*np.clip(x/.23,0,1)**2) if FEM else .05*(1-.5*np.clip(x/.25,0,1)))-np.abs(P[:,1]-yc),.215-np.abs(x-.02))
P=V+bn*.025;fr_=(V[:,2]>.9)&(V[:,1]>7.8)
T=[t for t in BT if all(fr_[i] for i in t)]
# subdividir para borde suave
T=[t for t in T if max(brow(P[t]))>-.25]
if FEM:P,w_b,T=sub(P,w,T)
else:w_b=w
P2,W2,T=sub(P,w_b,T);P2,W2,T=clip(P2,W2,T,brow(P2));put('brow',P2,W2,T)
# --- exportar
COLX={};BIASX={}
if 'CFG' not in globals():exec(open('acc.py').read())
head={'bones':B,'joints':{k:[round(float(x),4) for x in ((v-[0,G,0])*S)] for k,v in jp.items()},'parts':[]}
if COLX:head['colors']=COLX;head['bias']=BIASX
blob=b''
def al():
    global blob
    blob+=b'\0'*(-len(blob)%4)
tot=0
for n,(P,WW,T) in parts.items():
    P=(P-[0,G,0])*S
    i=np.argsort(-WW,1)[:,:4];x=np.take_along_axis(WW,i,1);x/=x.sum(1,keepdims=True);x=np.round(x*255);x[:,0]+=255-x.sum(1);x=x.astype(np.uint8)
    d=dict(name=n,nv=len(P),nt=len(T));al();d['p']=len(blob);blob+=np.round(P*16000).astype('<i2').tobytes();al()
    d['i']=len(blob);blob+=i.astype(np.uint8).tobytes();d['w']=len(blob);blob+=x.tobytes();d['t']=len(blob);blob+=T.astype('<u2').tobytes()
    head['parts'].append(d);tot+=len(T);print(n,len(P),len(T))
h=json.dumps(head).encode();h+=b' '*(-len(h)%4)
open(f'{SEX}.bin','wb').write(struct.pack('<I',len(h))+h+blob);print('bytes',4+len(h)+len(blob),'tris',tot)
if 'dbg' in sys.argv:
    P,WW,T=parts['shirt'];v=neckv(P);T=np.array(T)
    from collections import Counter
    c=Counter();[c.update([tuple(sorted((a,b)))]) for t in T for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))]
    bd=[e for e,n in c.items() if n==1];b=[i for e in bd for i in e if P[i,1]>5.2 and abs(P[i,0])<2]
    print(len(bd),np.round(v[b][:60],2))
    print(Counter(c.values()))
