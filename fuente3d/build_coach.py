# Arma un coach en 3D sobre el mismo cuerpo base. Uso: python3 build_coach.py sargento
import sys;NAME=sys.argv[1];sys.argv=['build.py','male']
CFG={'sargento':dict(musc=.95,age=.38)}[NAME]
src=open('build.py').read()
def rp(a,b):
    global src
    assert a in src,a;src=src.replace(a,b,1)
rp("B=(['tail'] if FEM else [])+['hips'","B=['jaw','hips'")
rp("def mp(b):\n","JAW={'jaw','special04','oris02','oris01','oris06','oris07'}\ndef mp(b):\n    if b.split('.')[0] in JAW or b.startswith('tongue'):return 'jaw'\n")
rp("if FEM:  # mismas","if True:  # mismas");rp("off['tail']=off['head']","off['jaw']=off['head']")
rp("jp={'hips'","jp={'jaw':bh('jaw'),'hips'")
rp("m=.30 if FEM else .55","m=CFG['musc']")
rp("tgt('mouth-corner-puller',.55,'expression/units/caucasian/')","ag=CFG['age']\nfor n_,s_ in(('caucasian-male-young',-ag),('caucasian-male-old',ag),('universal-male-young-averagemuscle-averageweight',-ag*(1-m)),('universal-male-young-maxmuscle-averageweight',-ag*m),('universal-male-old-averagemuscle-averageweight',ag*(1-m)),('universal-male-old-maxmuscle-averageweight',ag*m)):tgt(n_,s_)\ntgt('mouth-corner-puller',.12,'expression/units/caucasian/')")
A,E_=src.split('# --- exportar')
exec(A)
keep={k:parts[k] for k in('eyel','eyer')};parts.clear();COL={};BIAS={};PAT={}
hf=open('hair_f.py').read();exec(hf[:hf.index("def back(")])
def part(name,P,WW,T,col,bias=.0,pat=None):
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
OL='#6b7043';BK='#23241f'
ones=lambda P:np.ones(len(P))
# camisa arremangada
CUT=.80;P0=cloth(.21);rad=np.clip((.86-along(V,'uarmL','farmL'))/.2,0,1)
P2,W2,T=clip(P0,wt,TT,armval(P0,w,CUT));P2,W2,T=clip(P2,W2,T,P2[:,1]-1.35);P2,W2,T=clip(P2,W2,T,neckv(P2)+.18);part('shirt',P2,W2,T,OL,.022,'camo')
Pc=cloth(.30);P2,W2,T=clip(Pc,wt,TT,armval(Pc,w,CUT+.03));av=armval(P2,W2,CUT-.16);P2,W2,T=clip(P2,W2,T,np.where(av>5,-1,-av));part('cuff',P2,W2,T,'#565b36',.026)
# pantalón con caída dentro de las botas
yb=-5.0;bl=np.clip((V[:,1]-yb)/1.1,0,1);oP=.13+.10*np.clip((.8-V[:,1])/1.5,0,1)+.13*np.exp(-((V[:,1]-(yb+.35))/.42)**2)
SP=smooth(SM,tf,tv&(V[:,1]<.6)&(V[:,1]>-6),5);nP=normals(SP,tf);P=SP+nP*oP[:,None]
P2,W2,T=clip(P,wt,TT,1.85-P[:,1]);P2,W2,T=clip(P2,W2,T,P2[:,1]-(yb+.02));T=[t for t in T if W2[t][:,[B.index(x+s) for x in('farm','hand','fing')for s in 'LR']].sum()<.3]
part('pants',P2,W2,T,OL,.014,'camo')
# cinturón
P=cloth(.30);P2,W2,T=clip(P,wt,TT,1.80-P[:,1]);P2,W2,T=clip(P2,W2,T,P2[:,1]-1.38);T=[t for t in T if W2[t][:,[B.index(x+s) for x in('farm','hand','fing')for s in 'LR']].sum()<.3];part('belt',P2,W2,T,BK,.032)
zf=max(P2[i][2] for t in T for i in t if abs(P2[i][0])<.3)
rigid('buckle',[box([0,1.59,zf+.03],[.50,.40,.08])],'hips','#c9a13b',.036)
# bolsillos del pecho con tapa
def patch(name,off,cx,cy,hx,hy,col,bias,pat=None):
    P=cloth(off);T0=[t for t in TT if P[t][:,2].mean()>.35]
    P2,W2,T=P,wt,T0
    for s in(1,-1):
        pass
    out=[]
    for s in(1,-1):
        a,b_,T=clip(P,wt,T0,hx-np.abs(P[:,0]-s*cx));a,b_,T=clip(a,b_,T,hy-np.abs(a[:,1]-cy));out.append((a,b_,T))
    n=len(out[0][0]);part(name,np.vstack([out[0][0],out[1][0]]),np.vstack([out[0][1],out[1][1]]),list(out[0][2])+[[i+n for i in t] for t in out[1][2]],col,bias,pat)
patch('pocket',.27,.86,4.35,.36,.42,'#646940',.027,'camo');patch('flap',.31,.86,4.70,.40,.13,'#4e5331',.031)
# galones en los brazos
def arms_local(P):
    t=np.zeros(len(P));z=np.zeros(len(P));o=np.zeros(len(P))
    for s,sg in(('L',1),('R',-1)):
        a,b_=jp['uarm'+s],jp['farm'+s];d=(b_-a)/np.linalg.norm(b_-a);out=np.array([sg,0,0])-d*(d@np.array([sg,0,0]));out/=np.linalg.norm(out);zz=np.cross(d,out)*sg
        m=P[:,0]*sg>0;q=P[m]-a;t[m]=q@d;z[m]=q@zz;o[m]=q@out
    return t,z,o
P=cloth(.225);Ws=wt;T_=[t for t in TT if wt[t][:,[B.index('uarmL'),B.index('uarmR')]].sum()>1.2]
for _ in range(2):P,Ws,T_=sub(P,Ws,T_)
t_,z_,o_=arms_local(P);T_=[t for t in T_ if min(o_[t])>.12]
pcs=[]
for k in range(3):
    v=np.minimum(.058-np.abs(t_-(.62+.24*k)-np.abs(z_)*.55+.0),.40-np.abs(z_));a,b_,T=clip(P,Ws,T_,v);pcs.append((a,b_,T))
o=0;PP=[];WW_=[];TT_=[]
for a,b_,T in pcs:PP.append(a);WW_.append(b_);TT_+=[[i+o for i in t] for t in T];o+=len(a)
part('chevron',np.vstack(PP),np.vstack(WW_),TT_,'#e3bf55',.032)
# borcegos
foot=smooth(SM.copy(),tf,tv&(V[:,1]<-6.9),8);fn=normals(foot,tf);k=np.clip((-6.3-V[:,1])/.6,0,1)[:,None]
P=foot+fn*(.13+.12*k);P2,W2,T=clip(P,wt,TT,yb+.12-P[:,1]);P2[:,1]=np.maximum(P2[:,1],G+.05);part('boot',P2,W2,T,BK,.012)
q=P+fn*.09;P2,W2,T=clip(q,wt,TT,-7.80-q[:,1]);P2[:,1]=np.maximum(P2[:,1],G);part('bsole',P2,W2,T,'#0f100d',.02)
# piel visible
a=armval(V,w,CUT-.14);inside=(a>0)&(V[:,1]<5.95)&(V[:,1]>1.2);inside|=(V[:,1]<=1.3)&(ar<.2)
T=[t for t in BT if not all(inside[i] for i in t)];part('skin',V,w,T,'#d29a72')
for k,v in keep.items():parts[k]=v
# cejas gruesas y bajas, más juntas
def brow2(P):
    x=np.abs(P[:,0])-.30;yc=8.47+.10*np.clip((x+.18)/.4,0,1)-.10*np.clip((x-.16)/.2,0,1);return np.minimum(.075*(1-.45*np.clip(x/.25,0,1))-np.abs(P[:,1]-yc),.235-np.abs(x-.015))
bn=normals(V,bf);P=V+bn*.035;T=[t for t in BT if all(V[i,2]>.8 and V[i,1]>7.9 for i in t)];T=[t for t in T if max(brow2(P[t]))>-.25]
P1,W1,T=sub(P,w,T);P1,W1,T=sub(P1,W1,T);P2,W2,T=clip(P1,W1,T,brow2(P1));part('brow',P2,W2,T,'#4a3a2c',.012)
# pelo rapado
p,t=cap((.03,.05));q=np.zeros((len(p),len(B)));q[:,B.index('head')]=1;part('buzz',p,q,t,'#8a6a50',.008)
# bigote
kf=cKDTree(V[np.unique(np.array(BT))]);fv=V[np.unique(np.array(BT))];fnm=bn[np.unique(np.array(BT))]
def face(x,y):
    c=[i for i in range(len(fv)) if abs(fv[i,0]-x)<.10 and abs(fv[i,1]-y)<.10 and fv[i,2]>1.0];
    return max(fv[i,2] for i in c) if c else 1.3
st=[]
for sg in(-1,1):
    for k in range(9):
        u=k/8;y0=7.70-.12*u;pts=[];
        for m_,(x,dy) in enumerate([(.02,0),(.14,.0),(.27,-.05),(.39,-.13-.05*u)]):
            y=y0+dy;pts.append([sg*x,y,face(sg*x,min(y,7.60)-.02)+.045+.035*(1-u)-.015*m_])
        st.append(path(pts,.062,lambda c:[0,.2,1],.75,NS=6,tip=.25,root=.55))
rigid('mustache',st,'head','#4a3a2c',.012)
mp_,mt_=ball(np.array([0,0,0]),1.,12);rigid('mouth',[(mp_*[.25,.085,.13]+[0,7.485,1.345],mt_)],'head','#2c0f0d')
# boina ladeada
N=36;rings=[];C0=np.array([0,0,.42]);tilt=lambda f:8.83+.10*np.cos(f)-.03*np.sin(f)
for lv in range(9):
    R_=[]
    for k in range(N):
        f=2*np.pi*k/N;e=np.array([np.sin(f),0,np.cos(f)]);b0=C0+e*[.78,1,.98];b0[1]=tilt(f)
        s,n=surf(b0);s=s+n*.07;s[1]=tilt(f)
        rt_=max(0,-np.sin(f))  # cae hacia la derecha del personaje
        if lv==0:q=s-[0,.02,0]
        elif lv==1:q=s+e*.05+[0,.02,0]
        elif lv==2:q=s+e*.05+[0,.16,0]
        else:
            u=(lv-2)/6;rr=np.array([1.02,1,1.0]);ex=e*(np.sin(np.pi*min(1,u*1.0+.0)*.62+.35)*0+[0,.20,.27,.18,-.10,-.45,-.98][lv-2]) 
            hgt=[.16,.23,.34,.46,.55,.60,.61][lv-2]
            q=s+ex*[.8,1,.98]+[0,hgt,0]
            q=q+np.array([-.42*rt_*np.sin(np.pi*u),-.42*rt_*np.sin(np.pi*min(1,u*1.15)),0]) 
            q=q+np.array([-.10*u,0,-.05*u])
        R_.append(q)
    rings.append(R_)
def tube(rs):
    P=np.array(rs).reshape(-1,3);T=[]
    for a in range(len(rs)-1):
        for k in range(N):
            i0=a*N+k;i1=a*N+(k+1)%N;T+=[[i0,i1,i0+N],[i1,i1+N,i0+N]]
    return P,np.array(T)
last=np.array(rings[-1]);rings.append([list(last.mean(0)+[0,.01,0])]*N)
rigid('band',[tube(rings[:3])],'head','#17180f',.03);rigid('beret',[tube(rings[2:])],'head','#7d1f22',.03)
i=np.array(rings[3][3]);rigid('badge',[ball(np.array(rings[2][3])+[.02,.12,.06],.105,10)],'head','#e3bf55',.036)
# exportar
NAMEOUT=NAME;SEX=NAME
E_=E_.replace("'parts':[]}","'parts':[],'colors':COL,'bias':BIAS,'pat':PAT}",1)
exec(E_)
