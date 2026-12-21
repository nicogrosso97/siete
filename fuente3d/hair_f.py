# peinados de mujer (lo ejecuta build.py; usa sus funciones)
from scipy.interpolate import CubicSpline
rg=np.random.default_rng(7);U=lambda a,b_:rg.uniform(a,b_)
def path(pts,w0,nr,thick=.5,NS=5,tip=.05,root=.30):  # mechón libre que sigue una curva
    pts=np.array(pts,float);cs=CubicSpline(np.linspace(0,1,len(pts)),pts);N=max(7,len(pts)*2);P=[];T=[]
    for k in range(N+1):
        s_=k/N;c=cs(s_);d=cs(s_,1);d/=np.linalg.norm(d);n=np.array(nr(c),float);n-=d*(n@d);n/=np.linalg.norm(n)+1e-9;x=np.cross(n,d)
        q=w0*max(tip,np.sin(np.pi*(root+(1-root)*s_))**.75 if s_<1 else tip)
        for a in range(NS):
            an=2*np.pi*a/NS;P.append(c+x*np.cos(an)*q+n*np.sin(an)*q*thick)
    for k in range(N):
        for a in range(NS):
            i0=k*NS+a;i1=k*NS+(a+1)%NS;T+=[[i0,i0+NS,i1],[i1,i0+NS,i1+NS]]
    return fix(np.array(P),np.array(T),np.array(P)[NS*3:NS*4].mean(0),T[NS*3*2])
def fix(P,T,c,t):  # caras hacia afuera
    v=P[t];nn=np.cross(v[1]-v[0],v[2]-v[0]);return (P,T[:,::-1]) if nn@(v.mean(0)-c)<0 else (P,T)
def ball(c,R_,n=9):
    P=[];T=[];m_=n//2+1
    for i_ in range(m_+1):
        f=np.pi*i_/m_
        for k in range(n):
            an=2*np.pi*k/n;P.append(c+R_*np.array([np.sin(f)*np.cos(an),np.sin(f)*np.sin(an),np.cos(f)]))
    for i_ in range(m_):
        for k in range(n):
            a_=i_*n+k;b__=i_*n+(k+1)%n;T+=[[a_,a_+n,b__],[b__,a_+n,b__+n]]
    return fix(np.array(P),np.array(T),c,T[n*2*(m_//2)])
def back(name,tgt,n,seed,extra,tail=()):  # pelo tirante hacia atrás
    it=[cap((.09,.13))]
    for p in roots(n,lambda p:True,seed,.13):
        D=np.linalg.norm(tgt-p)
        if D<.2:continue
        it.append(lock(p,lambda q,n_:(tgt-q)+np.array([0,.10,0]),min(D*.95,1.1)/np.clip((p[1]-8.5)/.45,.4,1),U(.10,.135),lambda s:.12+.05*np.sin(np.pi*s),seg=8,thick=.42))
    it+=extra;P=[];T=[];o=0;W_=[]
    for k,(p,t) in enumerate(it+list(tail)):
        P.append(p);T.append(t+o);o+=len(p);q=np.zeros((len(p),len(B)));q[:,B.index('tail') if k>=len(it) else hd]=1;W_.append(q)
    put('hair_'+name,np.vstack(P),np.vstack(W_),np.vstack(T))
def at(z,y):  # punto de la nuca más cercano, apenas afuera
    q,n=surf(np.array([0,y,z]));return q+n*.12
tie=at(-1.2,8.80);jp['tail']=tie;print('atado',tie)
tl=[]
for k in range(18):
    a_=2*np.pi*k/18;ro=.09+.11*(k%2);ox,oz=np.cos(a_)*ro,np.sin(a_)*ro;L=U(1.9,2.3)
    tl.append(path([tie+[ox*.5,oz*.5,.02],tie+[ox*1.4,.10+oz,-.30],tie+[ox*1.9,-.45+oz*.6,-.55+oz*.5],tie+[ox*1.6,-1.2,-.56+oz*.5],tie+[ox*.7,-L,-.40+oz*.3]],U(.13,.17),lambda c:(c-tie)*[1,0,1]+[0,.01,-.3],.6))
back('cola',tie,190,11,[ball(tie+[0,.03,-.08],.17,10)],tl)
bun=at(-1.1,9.05)+np.array([0,.10,-.12]);ax_=np.array([0,.6,-.8]);bl=[ball(bun,.33,12)]
for k in range(12):
    a_=2*np.pi*k/12;e1=np.cos(a_)*np.array([1.,0,0])+np.sin(a_)*np.array([0,.8,.6]);e2=np.cross(ax_,e1)
    bl.append(path([bun+(e1*np.cos(q)+ax_*np.sin(q)*.9+e2*np.sin(q)*.6)*.36 for q in (-.9,-.3,.3,.9,1.4)],.12,lambda c:c-bun,.5))
back('rodete',bun,190,12,bl)
it=[cap((.12,.2))];px=.34
for p in roots(120,lambda p:p[1]>8.75 and p[2]<1.12,13,.125):  # arriba: raya al costado y cae hacia los lados
    sd=-1 if p[0]<px else 1;fr=np.clip((p[2]-.35)/.6,0,1)
    it.append(lock(p,lambda q,n,sd=sd,fr=fr,z=p[2]:np.array([sd*(1. if z>-.2 else .45),-.2,-.55*fr-(.75 if z<-.2 else .12)]),U(.75,.95),U(.13,.17),lambda s:.15+.10*np.sin(np.pi*min(1,s*.9)),seg=7,thick=.45))
for ly,(rx,rz,n_,lo,w_) in enumerate([(.86,.70,34,7.62,.15),(.95,.79,40,7.40,.16)]):  # cortina alrededor de la nuca
    for k in range(n_):
        f=np.radians(66+(294-66)*(k+U(-.2,.2))/(n_-1));e=np.array([np.sin(f),0,np.cos(f)]);C_=np.array([0,0,.17])
        P0=lambda y,m:C_+np.array([e[0]*rx*m,y,e[2]*rz*m])
        t0,nn=surf(P0(8.95,.72));yb=lo+U(-.05,.05)+.10*max(0,e[2])
        it.append(path([t0+nn*.08,P0(8.62,1.0),P0(8.25,1.05),P0(7.85,1.05),P0(yb,.93 if ly else .88)],w_*U(.9,1.1),lambda c,e=e:e,.38,NS=5,tip=.55,root=.45))
style('melena',it)
it=[cap((.14,.22))]
def free(c,r_):
    P_,T_=curl(np.array([0,9.0,-.3]),r_);it.append((P_-P_.mean(0)+c,T_))
for p in roots(190,lambda p:p[1]>8.5 and p[2]<1.15,14,.16):
    q,n=surf(p);free(q+n*U(.14,.2),U(.19,.24));free(q+n*U(.36,.44)+[U(-.05,.05)]*3,U(.18,.24))
for sd in (-1,1):
    for k in range(40):free([sd*U(.86,1.10),U(7.50,8.70),U(-.50,.22)],U(.18,.23))
for k in range(64):free([U(-.85,.85),U(7.50,8.75),U(-.82,-.58)],U(.18,.23))
style('rulos',it)
