# El Sensei: kimono blanco, cinturón negro, rodete, barba y bigote blancos, sandalias
W1_='#e6e1d3';W2_='#c9c1ad';HA='#eceae4'
armP=lambda P,WW,s0,s1:along(P,s0,s1)
# manga ancha: se abre hacia la muñeca
fl=np.zeros(len(V))
for s in 'LR':
    i_=[B.index(x+s) for x in('uarm','farm','hand')];m=wt[:,i_].sum(1)
    t=np.where(wt[:,B.index('farm'+s)]+wt[:,B.index('hand'+s)]>.5,1+np.clip(along(V,'farm'+s,'hand'+s),0,1),np.clip(along(V,'uarm'+s,'farm'+s),0,1));fl=np.maximum(fl,m*np.clip(t,0,2)/2)
S2=smooth(SM,tf,tv,6);n2=normals(S2,tf)
off=(.20+.30*fl**1.4+.12*np.clip((1.9-V[:,1])/1.4,0,1))*np.clip(.45+neckv(SM)/.9,.45,1)
P0=S2+n2*off[:,None]
VY=4.75;vo=lambda P:np.where(P[:,2]>.25,np.maximum(np.abs(P[:,0])-(P[:,1]-VY)*.34,VY-P[:,1]),9)
Ps,Ws,Ts=sub(P0,wt,TT)
def jacket(P,Ws,Ts,hem):
    P2,W2,T=clip(P,Ws,Ts,armval(P,Ws,.72,('farm','hand')));P2,W2,T=clip(P2,W2,T,P2[:,1]-hem);P2,W2,T=clip(P2,W2,T,neckv(P2)+.10);return clip(P2,W2,T,vo(P2))
P2,W2,T=jacket(Ps,Ws,Ts,.42);part('shirt',P2,W2,T,W1_,.020)
# solapas cruzadas y borde
Pl,Wl,Tl=sub(P0+n2*.055,wt,TT);fr=[t for t in Tl if Pl[t][:,2].mean()>.2]
a1,b1,T1=jacket(Pl,Wl,fr,1.2);a1,b1,T1=clip(a1,b1,T1,np.where(a1[:,1]>VY-.0,.27-(np.abs(a1[:,0])-(a1[:,1]-VY)*.34),-1))
d=lambda P:(P[:,0]*.955-(P[:,1]-VY)*.297)  # línea que baja en diagonal hacia la derecha del personaje
a2,b2,T2=clip(Pl,Wl,fr,.135-np.abs(d(Pl)-.125));a2,b2,T2=clip(a2,b2,T2,VY+.12-a2[:,1]);a2,b2,T2=clip(a2,b2,T2,a2[:,1]-1.5);a2,b2,T2=clip(a2,b2,T2,a2[:,0]+1.15)
multi('lapel',[(a1,b1,T1),(a2,b2,T2)],W2_,.026)
# pantalón ancho
oP=.16+.20*np.clip((.6-V[:,1])/5,0,1);SP=smooth(SM,tf,tv&(V[:,1]<.8),8);nP=normals(SP,tf);P=SP+nP*oP[:,None]
P2,W2,T=clip(P,wt,TT,1.6-P[:,1]);P2,W2,T=clip(P2,W2,T,P2[:,1]+6.35);part('pants',P2,W2,noarm(T,W2),W1_,.010)
# cinturón con nudo y puntas
P=S2+n2*.34;P2,W2,T=clip(P,wt,TT,1.98-P[:,1]);P2,W2,T=clip(P2,W2,T,P2[:,1]-1.60);T=noarm(T,W2);part('belt',P2,W2,T,'#1a1a1d',.030)
zf=max(P2[i][2] for t in T for i in t if abs(P2[i][0])<.3);nz=lambda c:[0,0,1]
kn=[path([[-.26,1.86,zf-.02],[-.08,1.82,zf+.13],[.10,1.74,zf+.13],[.26,1.70,zf-.02]],.17,nz,.55,NS=8,tip=.6,root=.5)]
for sg,L_ in((-1,1.45),(1,1.25)):kn.append(path([[.02*sg,1.78,zf+.10],[.20*sg,1.45,zf+.17],[.34*sg,1.05,zf+.12],[.42*sg,1.78-L_,zf+.05]],.135,nz,.22,NS=8,tip=.9,root=.8))
rigid('knot',kn,'hips','#1a1a1d',.034)
# sandalias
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
    rigid('sole'+s,[(p_,t_)],'foot'+s,'#8a6a45',.004)
    ty=lambda uu,vv:max([q[k,1] for k in range(len(q)) if abs(u[k]-uu)<.14 and abs(v[k]-vv)<.14]+[yl])
    ss_=[]
    for w_ in(-1,1):
        pt=[]
        for f_ in np.linspace(0,1,6):
            uu=um+ln*(.62-.95*f_);vv=.04+w_*.50*f_**.8;pt.append(c+ax*uu+sd*vv);pt[-1][1]=ty(uu,vv)+.05
        pt[-1][1]=yl+.05;ss_.append(path(pt,.075,lambda c_:[0,1,0],.5,tip=.8,root=.8))
    rigid('strap'+s,ss_,'foot'+s,'#1a1a1d',.02)
# piel: cara, cuello, escote, manos y pies
a=armval(V,w,.52,('farm','hand'));inside=(a>0)&(V[:,1]<5.9)&(V[:,1]>0)&~((V[:,2]>.3)&(V[:,1]>VY-.35)&(np.abs(V[:,0])<.75));inside|=(V[:,1]<=.1)&(V[:,1]>-5.9)&(ar<.2)
part('skin',V,w,[t for t in BT if not all(inside[i] for i in t)],'#dba780')
for k,v in keep.items():parts[k]=v
def bf_(P):
    x=np.abs(P[:,0])-.30;yc=8.53-.02*np.clip((x+.18)/.4,0,1)-.22*np.clip((x-.05)/.25,0,1)**2;return np.minimum(.085*(1-.3*np.clip(x/.25,0,1))-np.abs(P[:,1]-yc),.25-np.abs(x-.03))
brows(bf_,.06,'#f1efe9')
mp_,mt_=ball(np.array([0,0,0]),1.,12);rigid('mouth',[(mp_*[.25,.085,.13]+[0,7.485,1.345],mt_)],'head','#2c0f0d')
# pelo blanco tirante con rodete alto
exec(hf[hf.index("def back("):hf.index("# 1) cola")] if "# 1) cola" in hf else hf[hf.index("def back("):hf.index("tie=at(")])
bun=at(-.6,9.25)+np.array([0,.16,-.02]);ax_=np.array([0,.85,-.5]);bl=[ball(bun,.25,12)]
for k in range(10):
    a_=2*np.pi*k/10;e1=np.cos(a_)*np.array([1.,0,0])+np.sin(a_)*np.array([0,.5,.86]);e2=np.cross(ax_,e1);bl.append(path([bun+(e1*np.cos(q)+ax_*np.sin(q)*.9+e2*np.sin(q)*.6)*.27 for q in(-.9,-.3,.3,.9,1.4)],.10,lambda c:c-bun,.5))
back('rodete',bun,190,12,bl);COL['hair']=HA;BIAS['hair']=.012;rigid('tie',[path([bun+[-.2,-.16,.10],bun+[0,-.19,.22],bun+[.2,-.16,.10],bun+[.12,-.14,-.2],bun+[-.12,-.14,-.2],bun+[-.2,-.16,.10]],.05,lambda c:[0,1,0],.8,tip=1,root=1)],'head','#1a1a1d',.016)
# barba y bigote
rg=np.random.default_rng(9);U=lambda a,b_:rg.uniform(a,b_);bd=[]
for ly,(y0,L0,dz) in enumerate([(7.36,1.55,.02),(7.26,1.75,.0),(7.12,1.75,-.05),(6.98,1.6,-.14)]):
    for x in np.linspace(-.44,.44,9):
        x=x+U(-.02,.02);z=face(x,y0+.18*abs(x))+dz;L=L0*(1-.95*abs(x)**1.3)*U(.92,1.06);y=y0+.30*abs(x)
        bd.append(path([[x,y,z-.04],[x*.98,y-.14,z+.05],[x*.80,y-.45*L,z+.08],[x*.45,y-.8*L,z+.03],[x*.12,y-L,z-.04]],.12,lambda c:[0,.1,1],.7,NS=5,tip=.12,root=.5))
def cheek(sg,y,z):  # punto de la piel en el costado de la cara
    k=[i for i in range(len(fv)) if fv[i,0]*sg>.2 and abs(fv[i,1]-y)<.12 and abs(fv[i,2]-z)<.14]
    return fv[max(k,key=lambda q:fv[q,0]*sg)] if k else np.array([sg*.5,y,z])
for sg in(-1,1):  # patillas pegadas a la mejilla, que bajan hacia el mentón
    for r_ in range(4):
        for k in range(4):
            y=8.02-.17*k-.03*r_;z=.52+.13*r_+.09*k;pts=[]
            for m_ in range(4):
                q=cheek(sg,y-.17*m_,z+.10*m_).copy();q[0]+=sg*(.015+.03*np.sin(np.pi*m_/3));q[1]=y-.17*m_;q[2]=z+.10*m_;pts.append(q)
            bd.append(path(pts,.085,lambda c_,sg=sg:[sg,0,.25],.4,NS=5,tip=.25,root=.45))
rigid('beard',bd,'jaw',HA,.008)
mu=[]
for sg in(-1,1):
    for k in range(5):
        u=k/4;L=U(.75,.95);y0=7.68-.07*u;pts=[[sg*.03,y0,face(.03,7.58)+.05],[sg*.20,y0-.02,face(.2,7.58)+.06],[sg*(.36+.02*u),y0-.20,face(.36,7.45)+.07],[sg*(.42+.03*u),y0-.55,face(.36,7.3)+.08],[sg*(.40+.04*u),y0-L-.15,face(.3,7.2)+.02]];mu.append(path(pts,.06,lambda c:[0,.1,1],.8,NS=6,tip=.12,root=.5))
rigid('mustache',mu,'head',HA,.014)
