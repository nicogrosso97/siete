# Capitán Poder: traje azul con paneles, rayo dorado, antifaz, guantes, botas, cinturón y capa roja
BL='#2456c8';GD='#f2b632';NV='#101d4d';RD='#cf2030'
bu=np.unique(np.array(BT))
SB=smooth(V,bf,(V[:,1]<6.6)&(V[:,1]>-7.0)&(w[:,[B.index('hand'+s) for s in 'LR']+[B.index('fing'+s) for s in 'LR']].sum(1)<.3),3);nb=normals(SB,bf)
nk=lambda P:(6.86-(P[:,2]-.2)*.30+np.abs(P[:,0])*.05)-P[:,1]
fa=lambda P,W3:armval(P,W3,.42,('farm','hand'))
g_=np.full(len(V),9.)
for s in 'LR':
    m=w[:,[B.index(x+s) for x in('farm','hand','fing')]].sum(1)>.5;g_[m]=.45-along(V[m],'farm'+s,'hand'+s)
low=[t for t in BT if V[t][:,1].min()<7.2]
# traje
Q_=np.c_[w_full,g_]
P2,W2,T=clip(SB+nb*.045,Q_,low,nk(SB));P2,W2,T=clip(P2,W2,T,W2[:,-1]);P2,W2,T=clip(P2,W2,T,P2[:,1]+5.15);put('suit',P2,W2[:,:-1],T);COL['suit']=BL;BIAS['suit']=.004;PAT['suit']='heroe'
# borde dorado del cuello
a,b_,t=clip(SB+nb*.075,w_full,low,nk(SB));a,b_,t=clip(a,b_,t,.13-nk(a));put('trimc',a,b_,t);COL['trimc']=GD;BIAS['trimc']=.008
# guantes: mano entera y puño acampanado
P2,W2,T=clip(V+bn*.035,Q_,low,-g_);put('glove',P2,W2[:,:-1],T);COL['glove']=GD;BIAS['glove']=.004
its=[]
for s in 'LR':
    a_,b0=jp['farm'+s],jp['hand'+s];d=(b0-a_);L=np.linalg.norm(d);d/=L;x_=np.cross(d,[0,0,1.]);x_/=np.linalg.norm(x_);y_=np.cross(d,x_);m=np.where(w[:,B.index('farm'+s)]>.5)[0];rs=[]
    def rr(u,e,c):
        k=m[np.abs((V[m]-a_)@d/L-u)<.09];return ((V[k]-c)@e).max()
    for u,o_ in((.80,.05),(.62,.09),(.42,.17),(.30,.25),(.30,.19)):
        c=a_+d*L*u;rs.append([c+(x_*np.cos(q)+y_*np.sin(q))*(rr(u,x_*np.cos(q)+y_*np.sin(q),c)+o_) for q in np.linspace(0,2*np.pi,28,endpoint=False)])
    p_,t_=tube(rs);v=p_[t_];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);cc=a_+np.outer((v.mean(1)-a_)@d,d)
    if (n*(v.mean(1)-cc)).sum()<0:t_=t_[:,::-1]
    rigid('cuff'+s,[(p_,t_)],'farm'+s,GD,.006)
# botas
fs=smooth(SM,tf,tv&(V[:,1]<-2.5),3);fn_=normals(fs,tf);bt=lambda P:-4.35+.42*np.clip(P[:,2]/.8,-.6,1)-P[:,1]
Pk=fs+fn_*(.12+.10*np.clip((V[:,1]+5.2)/1.4,0,1))[:,None];P2,W2,T=clip(Pk,wt,TT,bt(Pk));part('boot',P2,W2,T,GD,.010)
Ps,Ws,Ts=sub(fs+fn_*(.16+.12*np.clip((V[:,1]+5.2)/1.4,0,1))[:,None],wt,[t for t in TT if fs[t][:,1].max()<-2.6 and fs[t][:,1].min()>-6]);a,b_,t=clip(Ps,Ws,Ts,bt(Ps));a,b_,t=clip(a,b_,t,.20-bt(a));part('trimb',a,b_,t,NV,.014)
for k,c_,bi in(('shoe',GD,.014),('sole',NV,.020)):
    P3,W3,T3=SHOES[k];part(k,P3,W3,[list(x) for x in T3],c_,bi)
# cinturón con hebilla
S2=smooth(SM,tf,tv,5);n2=normals(S2,tf);Pb,Wb,Tb=sub(S2+n2*.15,wt,noarm(TT,wt));a,b_,t=clip(Pb,Wb,Tb,1.98-Pb[:,1]);a,b_,t=clip(a,b_,t,a[:,1]-1.55);part('belt',a,b_,t,GD,.012)
zf=max(S2[i,2] for i in np.where(tv&(np.abs(S2[:,1]-1.76)<.25)&(np.abs(S2[:,0])<.3))[0])+.17
def disc(c,r_,h_,n_,col,name,bone,bias,ax=np.array([0,0,1.])):
    ux=np.cross([0,1.,0],ax);ux/=np.linalg.norm(ux);uy=np.cross(ax,ux);rs=[]
    for rr_,z_ in((r_,0),(r_,h_*.7),(r_*.88,h_),(.001,h_)):rs.append([c+ux*np.cos(q)*rr_+uy*np.sin(q)*rr_+ax*z_ for q in np.linspace(0,2*np.pi,n_,endpoint=False)])
    p_,t_=tube(rs);v=p_[t_];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
    if (n*(v.mean(1)-c)).sum()<0:t_=t_[:,::-1]
    return p_,t_
rigid('buckle',[disc(np.array([0,1.76,zf-.04]),.34,.10,28,0,0,0,0)],'hips','#fff0b8',.014)
# rayo del pecho
BO=np.array([[.30,5.55],[-.34,4.62],[-.02,4.62],[-.26,3.62],[.42,4.80],[.08,4.80],[.62,5.55]])-np.array([.10,.0])
def poly(P,B_=BO):
    p=P[:,:2];d=np.full(len(p),9.);ins=np.zeros(len(p),bool)
    for i in range(len(B_)):
        a_,b0=B_[i],B_[(i+1)%len(B_)];e=b0-a_;q=p-a_;h=np.clip(q@e/(e@e),0,1);d=np.minimum(d,np.linalg.norm(q-h[:,None]*e,axis=1));c_=((a_[1]>p[:,1])!=(b0[1]>p[:,1]))&(p[:,0]<(b0[0]-a_[0])*(p[:,1]-a_[1])/(b0[1]-a_[1]+1e-12)+a_[0]);ins^=c_
    return np.where(ins,d,-d)
tc=[t for t in TT if all(S2[i,2]>.3 and 2.8<S2[i,1]<6.4 and wt[i,[B.index(x+s) for x in('uarm','farm') for s in 'LR']].sum()<.4 for i in t)]
kb_=cKDTree(SB[bu]);Pn,Wn,Tn=S2.copy(),wt,tc
for _ in range(3):Pn,Wn,Tn=sub(Pn,Wn,Tn)
d_,i_=kb_.query(Pn,6);q_=1/(d_+.03);q_/=q_.sum(1,keepdims=True);nn_=(nb[bu][i_]*q_[...,None]).sum(1);nn_/=np.linalg.norm(nn_,axis=1,keepdims=True);h_=((Pn-(SB[bu][i_]*q_[...,None]).sum(1))*nn_).sum(1);Ps_=Pn-nn_*h_[:,None]
for nm,o_,ex,c_,bi in(('bolt0',.075,.085,NV,.010),('bolt',.10,0,GD,.016)):
    P3=Ps_+nn_*o_;P2,W2,T=clip(P3,Wn,Tn,poly(P3)+ex);part(nm,P2,W2,T,c_,bi)
# piel: cabeza y cuello
part('skin',V,w,[t for t in BT if V[t][:,1].max()>6.1 and nk(V[t]).min()<.35],'#e0a680')
for k,v in keep.items():parts[k]=v
def bf_(P):
    x=np.abs(P[:,0])-.30;yc=8.62+.05*x-.12*np.clip(x/.25,0,1)**2;return np.minimum(.055*(1-.45*np.clip(x/.25,0,1))-np.abs(P[:,1]-yc),.23-np.abs(x-.02))
brows(bf_,.05,'#2a1a12')
# antifaz
def mk(P):
    x=np.abs(P[:,0]);yc=8.25+.10*np.clip((x-.35)/.4,0,1);h=.135+.145*np.exp(-((x-.33)/.20)**2);m_=np.minimum(h-np.abs(P[:,1]-yc),P[:,2]-.62+.6*np.abs(P[:,1]-8.33));e=((x-.305)/.185)**2+((P[:,1]-8.215)/.115)**2;return np.minimum(m_,(e-1)*.09)
tm=[t for t in BT if all(V[i,2]>.35 and 7.75<V[i,1]<8.75 for i in t) and np.mean(((np.abs(V[t][:,0])-.305)/.15)**2+((V[t][:,1]-8.215)/.09)**2)>.9 and bn[t].mean(0)@(V[t].mean(0)-[0,8.2,.1])>0];P1,W1=V+bn*.035,w
for _ in range(2):P1,W1,tm=sub(P1,W1,tm)
P2,W2,T=clip(P1,W1,tm,mk(P1));part('mask',P2,W2,T,NV,.006)
mp_,mt_=ball(np.array([0,0,0]),1.,12);rigid('mouth',[(mp_*[.24,.075,.12]+[0,7.50,1.34],mt_)],'head','#3a1512')
# pelo al costado con jopo
rg=np.random.default_rng(5);U=lambda a,b_:rg.uniform(a,b_)
it=[cap((.08,.17))];px=.42
for p in roots(190,lambda p:p[1]>8.70,2,.115):
    sd=-1 if p[0]<px else 1;fr=np.clip((p[2]-.6)/.6,0,1)
    it.append(lock(p,lambda q,n,sd=sd,j=U(-.12,.12),fr=fr:np.array([sd*1.,.3,-.75+j+.1*fr]),U(.55,.75) if sd<0 else .32,U(.11,.15),lambda s,u=U(.11,.16),fr=fr,sd=sd:u+(.16*fr+.07)*np.sin(np.pi*min(1,s*1.0))*(sd<0)))
style('jopo',it);COL['hair']='#35211a';BIAS['hair']=.012
# capa
zb=lambda y:min([SB[i,2] for i in bu if abs(SB[i,1]-y)<.35 and w[i,[B.index(x+s) for x in('farm','hand','fing')for s in 'LR']].sum()<.2 and abs(SB[i,0])<2.2]+[9])
kt=cKDTree(SB[bu])
def push(p,g):
    p=np.array(p,float)
    for _ in range(4):
        d,i=kt.query(p,4);s_=SB[bu][i].mean(0);n=nb[bu][i].mean(0);n/=np.linalg.norm(n);h=(p-s_)@n
        if h<g:p=p+n*(g-h)
    return p
NU=48;us=np.linspace(-1,1,NU+1);lin=lambda u,tab:np.array([np.interp(abs(u),[t[0] for t in tab],[t[k] for t in tab]) for k in(1,2,3)])
R0=[(0,0,6.75,-.95),(.35,.62,6.72,-.70),(.62,1.05,6.52,-.15),(.82,1.22,6.25,.45),(1,1.28,5.80,.95)]
R1=[(0,0,6.35,-1.15),(.35,.75,6.33,-1.02),(.62,1.32,6.28,-.62),(.82,1.62,6.18,-.10),(1,1.72,6.00,.35)]
R2=[(0,0,5.8,-1.3),(.35,.75,5.8,-1.25),(.62,1.38,5.8,-1.05),(.82,1.80,5.8,-.80),(1,2.02,5.75,-.50)]
rows=[]
for tab,g in((R0,.13),(R1,.16),(R2,.20)):
    r_=[]
    for u in us:
        p=lin(u,tab);p[0]*=np.sign(u) or 1;r_.append(push(p,g))
    rows.append(r_)
z=-1.3;
for y in np.linspace(5.0,-6.4,15):
    if y>.0:z=min(z,zb(y)-.28)
    z-=.05;dn=(5.0-y)/11.4;r_=[]
    for u in us:
        f=.05+.20*dn;x=u*(1.98+.75*dn);r_.append([x,y+.10*dn*np.cos(u*9),z+.34*abs(u)**3*(1-dn*.6)+f*np.cos(u*np.pi*5.5)-f])
    rows.append(r_)
R_=np.array(rows)
R_[3]=(R_[2]+R_[4])/2*.4+R_[3]*.6
# la parte de los hombros: alisar y volver a apoyar sobre el traje
R1_=[];M_=np.linspace(0,1,4)
for a in range(4):R1_+= [R_[a]*(1-t)+R_[a+1]*t for t in ((0,.33,.66) if a<3 else (0,))]
R_=np.array(R1_+list(R_[4:]));K_=10
for it_ in range(14):
    Q2=R_.copy()
    Q2[1:K_,1:-1]=.4*R_[1:K_,1:-1]+.15*(R_[:K_-1,1:-1]+R_[2:K_+1,1:-1]+R_[1:K_,:-2]+R_[1:K_,2:]);Q2[0,1:-1]=.5*R_[0,1:-1]+.25*(R_[0,:-2]+R_[0,2:]);Q2[1:K_,0]=.5*R_[1:K_,0]+.25*(R_[:K_-1,0]+R_[2:K_+1,0]);Q2[1:K_,-1]=.5*R_[1:K_,-1]+.25*(R_[:K_-1,-1]+R_[2:K_+1,-1]);R_=Q2
    for a in range(K_):
        for k in range(NU+1):R_[a,k]=push(R_[a,k],.17 if a<2 else .20)
n_r=len(R_);Pc=R_.reshape(-1,3);Tc=[]
for a in range(n_r-1):
    for k in range(NU):
        i0=a*(NU+1)+k;Tc+=[[i0,i0+1,i0+NU+1],[i0+1,i0+NU+2,i0+NU+1]]
Tc=np.array(Tc);v=Pc[Tc];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
if n[-200:,2].sum()>0:Tc=Tc[:,::-1]
zc=lambda y:np.interp(-y,-R_[K_:,NU//2,1],R_[K_:,NU//2,2])
for k,y in(('capa1',5.2),('capa2',2.0),('capa3',-1.9)):jp[k]=np.array([0,y,zc(y)])
Wc=np.zeros((len(Pc),len(B)));sm_=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
y=Pc[:,1];c1=sm_(-5.9,-3.8,-y);c2=sm_(-3.2,-.8,-y);c3=sm_(.6,3.2,-y);ch=1-c1
Wc[:,B.index('capa1')]=c1*(1-c2);Wc[:,B.index('capa2')]=c1*c2*(1-c3);Wc[:,B.index('capa3')]=c1*c2*c3
dk,ik=kt.query(Pc,6);qk=1/(dk+.05);qk/=qk.sum(1,keepdims=True);near=(w[bu][ik]*qk[...,None]).sum(1);cx=np.zeros_like(near);cx[:,B.index('chest')]=1
mx=np.clip(1-(dk.min(1)-.30)/.5,0,1)[:,None];Wc+=ch[:,None]*(near*mx+cx*(1-mx));part('capa',Pc,Wc,[list(t) for t in Tc],RD,.004)
cl_=[]
for sg in(-1,1):
    c=push([sg*1.16,5.86,1.0],.10);d,i=kt.query(c,5);ax=nb[bu][i].mean(0);ax/=np.linalg.norm(ax);cl_.append(disc(c,.25,.12,22,0,0,0,0,ax))
rigid('clasp',cl_,'chest',GD,.022)
