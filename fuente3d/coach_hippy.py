# El Hippy: remera batik, chaleco de gamuza con flecos, oxford, sandalias, vincha, anteojos redondos, collar de la paz
HA='#6e4627';SU='#8a5a34'
S2=smooth(SM,tf,tv,6);n2=normals(S2,tf)
taper=np.clip(.40+neckv(SM)/.9,.40,1)
P0=S2+n2*((.19+.10*np.clip((2.2-V[:,1])/1.6,0,1))*taper)[:,None]
P2,W2,T=clip(P0,wt,TT,armval(P0,w,.66));P2,W2,T=clip(P2,W2,T,P2[:,1]-.75);P2,W2,T=clip(P2,W2,T,neckv(P2)-.05);part('shirt',P2,W2,T,'#ffffff',.018,'tiedye')
# chaleco abierto
Pv,Wv,Tv=sub(S2+n2*((.27+.12*np.clip((2.4-V[:,1])/1.4,0,1))*np.clip(.6+neckv(SM)/.9,.6,1))[:,None],wt,TT)
P2,W2,T=clip(Pv,Wv,Tv,armval(Pv,Wv,.02));P2,W2,T=clip(P2,W2,T,P2[:,1]-1.15);P2,W2,T=clip(P2,W2,T,neckv(P2)-.16);P2,W2,T=clip(P2,W2,T,np.where(P2[:,2]>.15,np.abs(P2[:,0])-(.62+.10*np.clip((P2[:,1]-3)/3,0,1)),9));part('vest',P2,W2,T,SU,.026)
rim=[i for i in set(np.array(T).ravel()) if abs(P2[i][1]-1.15)<.02];rim=sorted(rim,key=lambda i:np.arctan2(P2[i][0],P2[i][2]));fr=[];last=None
for i in rim:
    p=P2[i]
    if last is not None and np.linalg.norm(p-last)<.105:continue
    last=p;o_=np.array([p[0],0,p[2]-.2]);o_/=np.linalg.norm(o_)+1e-9;fr.append(path([p+[0,.05,0],p+o_*.11+[0,-.18,0],p+o_*.15+[0,-.46,0]],.038,lambda c,o_=o_:o_,.5,NS=4,tip=.5,root=.8))
rigid('fringe',fr,'hips','#7a4d2b',.026)
# pantalón oxford
kn=jp['shinL'][1];fl_=np.clip((kn+.3-V[:,1])/4.0,0,1)
SP=smooth(SM,tf,tv&(V[:,1]<.8),7);
for s,sg in(('L',1),('R',-1)):  # abrir la botamanga alrededor del eje de la pierna
    m=tv&(V[:,0]*sg>0)&(V[:,1]<kn+.3);a_,b_=jp['shin'+s],jp['foot'+s];t=(V[m,1]-a_[1])/(b_[1]-a_[1]);ax_=a_+(b_-a_)*t[:,None];d=SP[m]-ax_;d[:,1]=0;l=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;tr=(.46+.62*np.clip(t,0,1.1)**1.5)[:,None];k_=np.clip(t*3+.3,0,1)[:,None]
    q=ax_+d/l*np.maximum(l+.10,tr);q[:,1]=SP[m,1];q[:,2]+=.10*np.clip(t,0,1);SP[m]=SP[m]*(1-k_)+q*k_
nP=normals(SP,tf);P=SP+nP*(.13*np.clip((V[:,1]-kn)/1.5+.4,.4,1))[:,None]
P2,W2,T=clip(P,wt,TT,1.7-P[:,1]);P2,W2,T=clip(P2,W2,T,P2[:,1]+7.45);T=noarm(T,W2)
hemw=W2.copy()
for s in 'LR':  # la botamanga sigue a la pantorrilla, no al pie
    c_=[B.index('foot'+s),B.index('toe'+s)];hemw[:,B.index('shin'+s)]+=hemw[:,c_].sum(1);hemw[:,c_]=0
part('pants',P2,hemw,T,'#46658f',.010,'denim')
P=S2+n2*.20;P2,W2,T=clip(P,wt,TT,1.62-P[:,1]);P2,W2,T=clip(P2,W2,T,P2[:,1]-1.28);part('belt',P2,W2,noarm(T,W2),'#5a3a1e',.013)
sandals('#7a5230','#4a2f1a')
# piel
a=armval(V,w,.54);inside=(a>0)&(V[:,1]<5.85)&(V[:,1]>0);inside|=(V[:,1]<=.1)&(V[:,1]>-6.9)&(ar<.2)
part('skin',V,w,[t for t in BT if not all(inside[i] for i in t)],'#dfa87f')
for k,v in keep.items():parts[k]=v
def bf_(P):
    x=np.abs(P[:,0])-.30;yc=8.55-.09*np.clip((x)/.25,0,1)**2;return np.minimum(.052*(1-.4*np.clip(x/.25,0,1))-np.abs(P[:,1]-yc),.22-np.abs(x-.02))
brows(bf_,.035,HA)
mp_,mt_=ball(np.array([0,0,0]),1.,12);rigid('mouth',[(mp_*[.25,.085,.13]+[0,7.49,1.345],mt_)],'head','#3a1512')
# pelo largo con raya al medio
kb=cKDTree(P0[np.where(tv)[0]]);pbs=P0[np.where(tv)[0]];nbs=n2[np.where(tv)[0]]
def push(p,g=.16):  # que el pelo no se meta en el cuerpo
    p=np.array(p,float)
    for _ in range(3):
        d_,i=kb.query(p,4);s=pbs[i].mean(0);n=nbs[i].mean(0);n/=np.linalg.norm(n);h=(p-s)@n
        if h<g:p=p+n*(g-h)
    return p
rg=np.random.default_rng(21);U=lambda a,b_:rg.uniform(a,b_)
it=[cap((.12,.17))]
for p in roots(130,lambda p:p[1]>8.7 and p[2]<1.15,13,.12):
    sd=-1 if p[0]<0 else 1;fr_=np.clip((p[2]-.35)/.6,0,1)
    it.append(lock(p,lambda q,n,sd=sd,fr_=fr_,z=p[2]:np.array([sd*(1. if z>-.2 else .45),-.25,-.30*fr_-(.75 if z<-.2 else .10)]),U(.75,.95),U(.12,.16),lambda s:.13+.05*np.sin(np.pi*min(1,s*.9)),seg=7,thick=.42))
for ly,(rx,rz,n_,lo,w_) in enumerate([(.86,.72,34,6.3,.14),(.94,.80,42,5.75,.155)]):
    for k in range(n_):
        f=np.radians(58+(302-58)*(k+U(-.25,.25))/(n_-1));e=np.array([np.sin(f),0,np.cos(f)]);C_=np.array([0,0,.17]);yb=lo+U(-.35,.25);frt=e[2]>.05
        P_=lambda y,m:C_+np.array([e[0]*rx*m,y,e[2]*rz*m]);wv=U(0,6.28);t0,nn=surf(P_(8.95,.72));pts=[t0+nn*.07,P_(8.62,1.),P_(8.2,1.05),P_(7.75,1.03)]
        y=7.35
        while y>yb:
            q=P_(y,1.0 if not frt else .92);q[2]+=(.30*(7.35-y) if frt else 0);q[0]*=(1-.06*(7.35-y));q=push(q,.13+.05*ly);q=q+e*.045*np.sin(y*5+wv);pts.append(q);y-=.38
        pts.append(push(pts[-1]+[0,-.22,0],.10));it.append(path(pts,w_*U(.85,1.1),lambda c,e=e:e,.45,NS=5,tip=.16,root=.45))
style('largo',it);COL['hair']=HA;BIAS['hair']=.010
# vincha con nudo y puntas
tl_=lambda f:8.70+.05*np.cos(f)
HB=[ring(lambda f:tl_(f)-.10,.16),ring(lambda f:tl_(f)-.09,.255),ring(lambda f:tl_(f)+.09,.27),ring(lambda f:tl_(f)+.10,.17)]
rigid('band',[tube(HB)],'head','#c8412f',.016)
dm=[]
mid=(HB[1]+HB[2])/2
for k in range(0,N,4):
    e=np.array([np.sin(FA[k]),0,np.cos(FA[k])]);sx=np.array([e[2],0,-e[0]]);c=mid[k]+e*.025;Pq=np.array([c+[0,.065,0],c+sx*.07,c-[0,.065,0],c-sx*.07]);Tq=[[0,1,2],[0,2,3]];v=Pq[Tq[0]]
    if np.cross(v[1]-v[0],v[2]-v[0])@e<0:Tq=[t[::-1] for t in Tq]
    dm.append((Pq,np.array(Tq)))
rigid('dots',dm,'head','#f2c14e',.022)
k=int(N*.27);kp=mid[k];oe=np.array([np.sin(FA[k]),0,np.cos(FA[k])]);sx=np.array([oe[2],0,-oe[0]])
rigid('ends',[ball(kp+oe*.07,.10,9)]+[path([kp+oe*.08,kp+oe*.17-sx*(.05+.1*m)+[0,-.35,0],kp+oe*.13-sx*(.07+.16*m)+[0,-.85-.2*m,0]],.075,lambda c:oe,.3,NS=6,tip=.7,root=.6) for m in(0,1)],'head','#c8412f',.024)
# anteojos redondos
gl=[];ln=[];zg=1.68;yg=8.17
for sg in(-1,1):
    c=np.array([sg*.305,yg,zg]);tilt_=np.array([sg*.10,-.05,1.]);tilt_/=np.linalg.norm(tilt_);u_=np.cross([0,1,0],tilt_);u_/=np.linalg.norm(u_);v_=np.cross(tilt_,u_);M_=26;rs=[]
    for a_ in range(M_+1):
        q=2*np.pi*a_/M_;d=u_*np.cos(q)+v_*np.sin(q);rs.append([c+d*(.215+.022*np.cos(x))+tilt_*.022*np.sin(x) for x in np.linspace(0,2*np.pi,8,endpoint=False)])
    p_,t_=tube(rs);gl.append(fix(p_,t_,np.array(rs[0]).mean(0),t_[0]))
    Pq=[c]+[c+(u_*np.cos(q)+v_*np.sin(q))*.21 for q in np.linspace(0,2*np.pi,24,endpoint=False)];Tq=[[0,1+i,1+(i+1)%24] for i in range(24)];Pq=np.array(Pq);v3=Pq[Tq[0]]
    if np.cross(v3[1]-v3[0],v3[2]-v3[0])@tilt_<0:Tq=[t[::-1] for t in Tq]
    ln.append((Pq,np.array(Tq)));gl.append(path([[sg*.52,yg+.05,zg-.03],[sg*.70,yg+.06,1.30],[sg*.80,yg+.05,.75],[sg*.80,yg-.02,.45]],.026,lambda c:[0,1,0],1,NS=6,tip=1,root=1))
gl.append(path([[-.10,yg+.06,zg+.02],[0,yg+.10,zg+.06],[.10,yg+.06,zg+.02]],.024,lambda c:[0,0,1],1,NS=6,tip=1,root=1))
rigid('frame',gl,'head','#c9a13b',.014);rigid('lens',ln,'head','#7a4fb0',.012)
# barba y bigote cortos
bd=[]
for y0,L0,dz in((7.36,.42,.0),(7.24,.50,.0),(7.10,.55,-.05),(6.98,.5,-.14)):
    for x in np.linspace(-.46,.46,10):
        z=face(x,y0+.18*abs(x))+dz;L=L0*U(.8,1.1);y=y0+.30*abs(x);bd.append(path([[x,y,z-.03],[x,y-.12,z+.045],[x*.95,y-.6*L,z+.05],[x*.8,y-L,z+.0]],.088,lambda c:[0,.1,1],.6,NS=5,tip=.15,root=.55))
def cheek(sg,y,z):
    k=[i for i in range(len(fv)) if fv[i,0]*sg>.2 and abs(fv[i,1]-y)<.12 and abs(fv[i,2]-z)<.14]
    return fv[max(k,key=lambda q:fv[q,0]*sg)] if k else np.array([sg*.5,y,z])
for sg in(-1,1):
    for r_ in range(4):
        for k in range(3):
            y=7.95-.17*k-.03*r_;z=.55+.13*r_+.09*k;pts=[]
            for m_ in range(3):
                q=cheek(sg,y-.15*m_,z+.09*m_).copy();q[0]+=sg*(.012+.02*np.sin(np.pi*m_/2));q[1]=y-.15*m_;q[2]=z+.09*m_;pts.append(q)
            bd.append(path(pts,.075,lambda c_,sg=sg:[sg,0,.25],.35,NS=5,tip=.25,root=.45))
rigid('beard',bd,'jaw',HA,.006)
mu=[]
for sg in(-1,1):
    for k in range(6):
        u=k/5;y0=7.68-.09*u;pts=[[sg*.02,y0,face(.02,7.57)+.045],[sg*.17,y0-.01,face(.17,7.57)+.055],[sg*.32,y0-.09,face(.32,7.48)+.055],[sg*.43,y0-.27-.08*u,face(.40,7.35)+.05]];mu.append(path(pts,.052,lambda c:[0,.2,1],.75,NS=5,tip=.2,root=.55))
rigid('mustache',mu,'head',HA,.012)
# collar de cuentas con el símbolo de la paz
Lc=[];cols={'#c8412f':[],'#f2c14e':[],'#2f8f83':[]};cy=lambda a_:6.02-.98*(.5+.5*np.cos(a_))**1.6
for q in range(44):
    if np.cos(-np.pi+2*np.pi*q/44)<-.45:continue
    a_=-np.pi+2*np.pi*q/44;p=np.array([.62*np.sin(a_),cy(a_)+.28*(1-np.cos(a_))/2,.10+.75*np.cos(a_)]);p=push(p,.12);cols[list(cols)[q%3]].append(ball(p,.052,6))
for n_,(c_,l_) in enumerate(cols.items()):rigid(f'bead{n_}',l_,'chest',c_,.030)
pc=push([0,cy(0)-.26,1.4],.10);pc=push([0,cy(0)-.24,pc[2]],.12)
w0=.032;rs=[];M_=26
for a_ in range(M_+1):
    q=2*np.pi*a_/M_;d=np.array([np.cos(q),np.sin(q),0]);rs.append([pc+d*(.20+w0*np.cos(x))+np.array([0,0,1])*w0*np.sin(x) for x in np.linspace(0,2*np.pi,7,endpoint=False)])
p_,t_=tube(rs);bar=lambda a,b_:path([pc+a,pc+(np.array(a)+b_)/2,pc+b_],w0,lambda c:[0,0,1],1,NS=6,tip=1,root=1)
rigid('peace',[fix(p_,t_,np.array(rs[0]).mean(0),t_[0]),bar(np.array([0,.2,0]),np.array([0,-.2,0])),bar(np.array([0,0,0]),np.array([.14,-.14,0])),bar(np.array([0,0,0]),np.array([-.14,-.14,0]))],'chest','#d9b24a',.034)
