# Arma un coach en 3D sobre el mismo cuerpo base. Uso: python3 build_coach.py sargento
import sys;NAME=sys.argv[1];GIRL=NAME in('luna',);sys.argv=['build.py','female' if GIRL else 'male']
CFG={'sargento':dict(musc=.95,age=.38,smile=.12),'sensei':dict(musc=.25,age=.85,smile=.35),'hippy':dict(musc=.22,age=.12,smile=.75),'luna':dict(musc=.35,age=0,smile=.85),'heroe':dict(musc=1.0,age=.12,smile=.85),'coach1':dict(musc=.72,age=0,smile=.95)}[NAME]
src=open('build.py').read()
def rp(a,b):
    global src
    assert a in src,a;src=src.replace(a,b,1)
rp("B=(['tail'] if FEM else [])+['hips'","B=(['tailL','tailR'] if NAME=='luna' else ['capa1','capa2','capa3'] if NAME=='heroe' else [])+['jaw']+[f'd{f}{p}{s}' for s in 'LR' for f in range(1,6) for p in(1,2,3)]+['hips'")
rp("def mp(b):\n","JAW={'jaw','special04','oris02','oris01','oris06','oris07'}\ndef mp(b):\n    if b.split('.')[0] in JAW or b.startswith('tongue'):return 'jaw'\n    if b.startswith('finger'):return 'd'+b[6]+b[8]+b[-1]\n")
rp("if FEM:  # mismas","if True:  # mismas");rp("off['tail']=off['head']","off['jaw']=off['head']\n    for x in off:\n        if x[0]=='d' and x[1:2].isdigit():off[x]=off['hand'+x[-1]]")
rp("x=g+k[-1] if g else k","x=g+k[-1] if g else ('hand'+k[-1] if k[0]=='e' and k[1:2].isdigit() else k)")
rp("jp={'hips'","jp={**{f'd{f}{p}{s}':bh(f'finger{f}-{p}.{s}') for s in 'LR' for f in range(1,6) for p in(1,2,3)},**{f'e{f}{s}':bt(f'finger{f}-3.{s}') for s in 'LR' for f in range(1,6)},'jaw':bh('jaw'),'hips'")
rp("m=.30 if FEM else .55","m=CFG['musc']")
rp("tgt('mouth-corner-puller',.55,'expression/units/caucasian/')","ag=CFG['age']\nfor n_,s_ in(('caucasian-male-young',-ag),('caucasian-male-old',ag),('universal-male-young-averagemuscle-averageweight',-ag*(1-m)),('universal-male-young-maxmuscle-averageweight',-ag*m),('universal-male-old-averagemuscle-averageweight',ag*(1-m)),('universal-male-old-maxmuscle-averageweight',ag*m)):tgt(n_,s_)\ntgt('mouth-corner-puller',CFG['smile'],'expression/units/caucasian/')")
if GIRL:src=src.replace('caucasian-male','caucasian-female').replace('universal-male','universal-female');rp("if FEM:exec(open('hair_f.py').read())",'if FEM:pass')
A,E_=src.split('# --- exportar')
exec(A)
# juntar los dedos (saludo, palmas)
for s in 'LR':
    kn={f:jp[f'd{f}1{s}'] for f in(2,3,4,5)};tp={f:jp[f'e{f}{s}'] for f in(2,3,4,5)}
    nr=np.cross(kn[2]-kn[5],(tp[3]+tp[4])/2-(kn[3]+kn[4])/2);nr/=np.linalg.norm(nr);fl=lambda v:v-nr*(v@nr)
    m_=fl(tp[3]-kn[3])/np.linalg.norm(fl(tp[3]-kn[3]))+fl(tp[4]-kn[4])/np.linalg.norm(fl(tp[4]-kn[4]));m_/=np.linalg.norm(m_)
    for f in(2,3,4,5):
        d=fl(tp[f]-kn[f]);d/=np.linalg.norm(d);an=np.arctan2(np.cross(d,m_)@nr,d@m_)*.92
        wf=np.zeros(len(V))
        for k_ in(1,2,3):
            for v_,x_ in W[f'finger{f}-{k_}.{s}']:wf[v_]+=x_
        q=V-kn[f];a_=an*np.clip(wf,0,1)[:,None];ro=q*np.cos(a_)+np.cross(nr,q)*np.sin(a_)+nr*(q@nr)[:,None]*(1-np.cos(a_));I_=wf>0;V[I_]=(kn[f]+ro)[I_]
        for k_ in [f'd{f}{p}{s}' for p in(1,2,3)]+[f'e{f}{s}']:
            q_=jp[k_]-jp[f'd{f}1{s}'];jp[k_]=jp[f'd{f}1{s}']+q_*np.cos(an)+np.cross(nr,q_)*np.sin(an)+nr*(q_@nr)*(1-np.cos(an))
w_full=w.copy()  # la ropa usa un solo hueso de dedos; la piel, todas las falanges
for M in(w,wt):
    for s in 'LR':
        c_=[B.index(f'd{f}{p}{s}') for f in range(1,6) for p in(1,2,3)];M[:,B.index('fing'+s)]+=M[:,c_].sum(1);M[:,c_]=0
ar=arm('L')+arm('R')
SHOES={k:parts[k] for k in('shoe','sole')};keep={k:parts[k] for k in('eyel','eyer')};parts.clear();COL={};BIAS={};PAT={}
hf=open('hair_f.py').read();exec(hf[:hf.index("def back(")])
def part(name,P,WW,T,col,bias=.0,pat=None):
    if name=='skin':WW=w_full
    put(name,P,WW,T);COL[name]=col;BIAS[name]=bias
    if pat:PAT[name]=pat
def rigid(name,items,bone,col,bias=.0,pat=None):
    P=[];T=[];o=0
    for p,t in items:P.append(p);T.append(np.array(t)+o);o+=len(p)
    P=np.vstack(P);q=np.zeros((len(P),len(B)));q[:,B.index(bone)]=1;part(name,P,q,np.vstack(T),col,bias,pat)
def box(c,s,R_=None):
    P=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*np.array(s)/2
    if R_ is not None:P=P@R_.T
    T=[[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]]
    P=P+np.array(c);i=np.array(T).ravel();return P[i],np.arange(36).reshape(-1,3)
bn=normals(V,bf);
kf=cKDTree(V[np.unique(np.array(BT))]);fv=V[np.unique(np.array(BT))];fnm=bn[np.unique(np.array(BT))]
def face(x,y):
    c=[i for i in range(len(fv)) if abs(fv[i,0]-x)<.10 and abs(fv[i,1]-y)<.10 and fv[i,2]>1.0];
    return max(fv[i,2] for i in c) if c else 1.3
def tube(rs):
    rs=np.array(rs);N_=rs.shape[1];P=rs.reshape(-1,3);T=[]
    for a in range(len(rs)-1):
        for k in range(N_):
            i0=a*N_+k;i1=a*N_+(k+1)%N_;T+=[[i0,i1,i0+N_],[i1,i1+N_,i0+N_]]
    return P,np.array(T)
def noarm(T,W2):return [t for t in T if W2[t][:,[B.index(x+s) for x in('farm','hand','fing')for s in 'LR']].sum()<.3]
def multi(name,pcs,col,bias,pat=None):
    o=0;PP=[];WW_=[];TT_=[]
    for a,b_,T in pcs:PP.append(a);WW_.append(b_);TT_+=[[i+o for i in t] for t in T];o+=len(a)
    part(name,np.vstack(PP),np.vstack(WW_),TT_,col,bias,pat)
def brows(f,off,col):
    P=V+bn*off;T=[t for t in BT if all(V[i,2]>.8 and V[i,1]>7.9 for i in t)];T=[t for t in T if max(f(P[t]))>-.25]
    P1,W1,T=sub(P,w,T);P1,W1,T=sub(P1,W1,T);P2,W2,T=clip(P1,W1,T,f(P1));part('brow',P2,W2,T,col,.012)
N=56;C0=np.array([0,0,.42]);FA=2*np.pi*np.arange(N)/N
def ring(y,off):
    R_=[]
    for f in FA:
        e=np.array([np.sin(f),0,np.cos(f)]);b0=C0+e*[.78,1,.98];b0[1]=y(f);s,n=surf(b0);h=n*[1,0,1];h/=np.linalg.norm(h);s=s+h*off;s[1]=y(f);R_.append(s)
    return np.array(R_)
def sandals(c1_,c2_):
    foot=SM.copy();fn=normals(V,bf);Fv=np.unique(np.array([t for t in BT if V[t][:,1].max()<-7.3]));it=[];st_=[]
    for s,sg in(('L',1),('R',-1)):
        q=V[Fv];q=q[q[:,0]*sg>0];c=q.mean(0);ax=jp['toe'+s]-jp['foot'+s];ax[1]=0;ax/=np.linalg.norm(ax);sd=np.array([ax[2],0,-ax[0]]);u=(q-c)@ax;v=(q-c)@sd;ln=(u.max()-u.min())/2+.10;um=(u.max()+u.min())/2;yl=q[:,1].min()
        rg_=[]
        for y_,k_ in((G,.96),(G+.02,1.),(yl-.005,1.),(yl+.0,.93)):
            r_=[]
            for a_ in np.linspace(0,2*np.pi,36,endpoint=False):
                uu=um+ln*np.cos(a_);sel=np.abs(u-uu)<.22;hw=max(.30,np.abs(v[sel]).max()+.05 if sel.any() else .30);e=np.sin(a_);p=c+ax*(um+(uu-um)*k_)+sd*(np.sign(e)*abs(e)**.6*hw*k_);p[1]=y_;r_.append(p)
            rg_.append(r_)
        top_=[list(np.mean(rg_[-1],0))]*36;p_,t_=tube(rg_+[top_]);v_=p_[t_[36*2]];nn=np.cross(v_[1]-v_[0],v_[2]-v_[0])
        if nn@(v_.mean(0)-p_.mean(0))<0:t_=t_[:,::-1]
        rigid('sole'+s,[(p_,t_)],'foot'+s,c1_,.004)
        ty=lambda uu,vv:max([q[k,1] for k in range(len(q)) if abs(u[k]-uu)<.14 and abs(v[k]-vv)<.14]+[yl])
        ss_=[]
        for w_ in(-1,1):
            pt=[]
            for f_ in np.linspace(0,1,6):
                uu=um+ln*(.62-.95*f_);vv=.04+w_*.50*f_**.8;pt.append(c+ax*uu+sd*vv);pt[-1][1]=ty(uu,vv)+.05
            pt[-1][1]=yl+.05;ss_.append(path(pt,.075,lambda c_:[0,1,0],.5,tip=.8,root=.8))
        rigid('strap'+s,ss_,'foot'+s,c2_,.02)
exec(open(f'coach_{NAME}.py').read())
# exportar
NAMEOUT=NAME;SEX=NAME
E_=E_.replace("'parts':[]}","'parts':[],'colors':COL,'bias':BIAS,'pat':PAT}",1)
exec(E_)
