# Luna, la porrista: musculosa roja con vivos blancos y un 7, pollera tableada, medias altas, zapatillas, dos colitas con moños y pompones
RD='#d9262e';WH_='#f7f5f0';HA='#d6a252'
S2=smooth(SM,tf,tv,5);n2=normals(S2,tf)
taper=np.clip(.45+neckv(SM)/.9,.45,1)
P0=S2+n2*(.15*taper)[:,None]
aw=lambda W3:W3[:,[B.index(x+s) for x in('uarm','farm','hand','fing')for s in 'LR']].sum(1)
nk=lambda P:(6.42-(P[:,2]-.2)*.30+np.abs(P[:,0])*.45)-P[:,1]  # escote en V suave
P2,W2,T=clip(P0,wt,TT,.46-aw(wt));P2,W2,T=clip(P2,W2,T,P2[:,1]-2.2);P2,W2,T=clip(P2,W2,T,nk(P2)-.03);part('shirt',P2,W2,T,RD,.018)
Pt,Wt,Tt=sub(S2+n2*(.185*taper)[:,None],wt,TT);pcs=[]
a,b_,t=clip(Pt,Wt,Tt,nk(Pt));pcs.append(clip(a,b_,t,.19-nk(a)))
a,b_,t=clip(Pt,Wt,Tt,.50-aw(Wt));pcs.append(clip(a,b_,t,aw(b_)-.32))
multi('trimv',pcs,WH_,.026)
# el 7 del pecho
tc=[t for t in TT if all(S2[i,2]>.4 and 2.9<S2[i,1]<6.2 and ar[i]<.3 for i in t)];Pn,Wn,Tn=S2+n2*.20,wt,tc
for _ in range(3):Pn,Wn,Tn=sub(Pn,Wn,Tn)
def seven(P):
    x,y=P[:,0],P[:,1];top=np.minimum(.13-np.abs(y-5.02),.46-np.abs(x));A_=np.array([.37,5.10]);B_=np.array([-.13,3.72]);d=B_-A_;L=np.linalg.norm(d);d/=L;u=(x-A_[0])*d[0]+(y-A_[1])*d[1];v=np.abs((x-A_[0])*d[1]-(y-A_[1])*d[0]);return np.maximum(top,np.minimum(.145-v,np.minimum(u,L-u)))
P2,W2,T=clip(Pn,Wn,Tn,seven(Pn));part('num',P2,W2,T,WH_,.028)
# calza corta y pollera tableada
P=S2+n2*.07;P2,W2,T=clip(P,wt,TT,2.4-P[:,1]);P2,W2,T=clip(P2,W2,T,legval(P2,W2,.24));part('shorts',P2,noarm(T,W2) and W2,noarm(T,W2),RD,.010)
bv=S2[tv&(ar<.15)]
def rad(y,e,c):
    s=bv[np.abs(bv[:,1]-y)<.30];return ((s-c)@e).max()
ys=[2.62,2.45,2.28,2.1,1.7,1.2,.7,.2,-.35,-.9,-1.45,-1.72];NP=28;M_=NP*4;FB=2*np.pi*np.arange(M_)/M_;R_=[]
prev=None
for y in ys:
    s=bv[np.abs(bv[:,1]-y)<.3];c=np.array([0,y,(s[:,2].min()+s[:,2].max())/2]);r_=np.array([rad(y,np.array([np.sin(f),0,np.cos(f)]),c) for f in FB])
    if prev is not None:r_=np.maximum(r_,prev[0]-.02) if y<1.3 else r_
    prev=(r_,);dn=np.clip((2.1-y)/3.8,0,1);g=[];base=r_+.17+.62*dn**1.1
    for k in range(M_):
        pl=[1,1,-1,-.6][k%4]*(.035+.12*dn)*(y<2.05);e=np.array([np.sin(FB[k]),0,np.cos(FB[k])]);g.append(c+e*(base[k]+pl))
    R_.append(g)
R_=np.array(R_)
def skw(P):
    q=np.zeros((len(P),len(B)));dn=np.clip((1.3-P[:,1])/2.6,0,1)*.62;x=np.clip((P[:,0]+.7)/1.4,0,1);x=x*x*(3-2*x);up=np.clip((P[:,1]-1.7)/1.0,0,1)*.7
    q[:,B.index('thighL')]=dn*x;q[:,B.index('thighR')]=dn*(1-x);q[:,B.index('spine')]=up;q[:,B.index('hips')]=1-dn-up;return q
def strip(rs):
    p,t=tube(rs);v=p[t];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);return p,(t[:,::-1] if (n*(v.mean(1)*[1,0,1])).sum()<0 else t)
p,t=strip(R_[3:]);part('skirt',p,skw(p),[list(x) for x in t],RD,.018)
off=lambda rr,o:rr+np.array([[np.sin(f),0,np.cos(f)] for f in FB])*o
p,t=strip([off(R_[0],-.05),R_[0],R_[1],R_[2],R_[3],off(R_[3],-.04)]);pc=[(p,skw(p),[list(x) for x in t])]
hm=lambda f:R_[-2]*(1-f)+R_[-1]*f
p,t=strip([off(R_[-2],.022),off(hm(.75),.022)]);pc.append((p,skw(p),[list(x) for x in t]));multi('trims',pc,WH_,.022)
# medias altas con rayas y zapatillas
fs=smooth(SM,tf,tv&(V[:,1]<-3.5),4);fn_=normals(fs,tf);Pk=fs+fn_*.075
sh=lambda y:y+0*Pk[:,1]
P2,W2,T=clip(Pk,wt,TT,-4.35-Pk[:,1]);part('sock',P2,W2,T,WH_,.010)
Ps,Ws,Ts=sub(fs+fn_*.095,wt,[t for t in TT if fs[t][:,1].max()<-3.2 and fs[t][:,1].min()>-6]);pcs=[]
for hi,lo in((-4.50,-4.68),(-4.82,-5.00)):
    a,b_,t=clip(Ps,Ws,Ts,hi-Ps[:,1]);pcs.append(clip(a,b_,t,a[:,1]-lo))
multi('trimk',pcs,RD,.014)
def fw(W3):
    q=W3.copy()
    if q.shape[1]!=len(B):raise SystemExit('pesos')
    return q
for k,c_,bi in(('shoe','#ffffff',.016),('sole',RD,.020)):
    P3,W3,T3=SHOES[k];part(k,P3,fw(W3),[list(x) for x in T3],c_,bi)
# cordones / detalle rojo del lado
# piel
inside=(ar<.30)&(nk(V)>.25)&(V[:,1]>2.3)|((V[:,1]<=2.35)&(V[:,1]>.6)&(ar<.2))|(V[:,1]<-4.6)
part('skin',V,w,[t for t in BT if not all(inside[i] for i in t)],'#eab596')
for k,v in keep.items():parts[k]=v
def bf_(P):
    x=np.abs(P[:,0])-.30;yc=8.56-.17*(x-.04)**2*2;return np.minimum(.036*(1-.6*np.clip(x/.23,0,1)**2)-np.abs(P[:,1]-yc),.205-np.abs(x-.02))
brows(bf_,.03,'#9b6a35')
def patch(name,f,off,col,box_,bias,ns=3):
    x0,x1,y0_,y1=box_;T=[t for t in BT if all(V[i,2]>.95 and x0<abs(V[i,0])+1e-9<x1 and y0_<V[i,1]<y1 and bn[i,2]>.05 for i in t)];P1,W1=V+bn*off,w
    for _ in range(ns):P1,W1,T=sub(P1,W1,T)
    P2,W2,T=clip(P1,W1,T,f(P1));part(name,P2,W2,T,col,bias)
# labios
def lips(P):
    x=np.abs(P[:,0]);y=P[:,1];k=np.clip(x/.255,0,1);up=7.650-.075*k**1.6-.014*np.exp(-(x/.04)**2);lo=7.475+.10*k**2.2;return np.minimum(up-y,y-lo)
patch('lips',lips,.010,'#d4707a',(-1,.42,7.35,7.75),.006,2)
mp_,mt_=ball(np.array([0,0,0]),1.,12);rigid('mouth',[(mp_*[.20,.07,.10]+[0,7.565,1.40],mt_)],'head','#4a1519')
# pestañas
ls=[]
for sg in(-1,1):
    ec=np.array([sg*.305,8.215,1.08]);re_=.335
    prev=[]
    for k,a_ in enumerate(np.linspace(20,160,9)):
        a_=np.radians(a_);x=ec[0]+sg*(-np.cos(a_))*-.185;y=8.215+np.sin(a_)*.105
        z=max([V[i,2] for i in np.where((np.abs(V[:,0]-x)<.05)&(np.abs(V[:,1]-y)<.05)&(V[:,2]>1.1))[0] if i in set(body)]+[1.36]);prev.append([x,y,z+.02])
    ls.append(path(prev,.022,lambda c:[0,.2,1],.8,NS=5,tip=.4,root=.35))
    o_=np.array(prev[0] if abs(prev[0][0])>abs(prev[-1][0]) else prev[-1]);ls.append(path([o_,o_+[sg*.04,.025,-.01],o_+[sg*.08,.065,-.03]],.018,lambda c:[0,.2,1],.8,NS=4,tip=.1,root=.6))
rigid('lash',ls,'head','#3a2218',.010)
# pelo: raya al medio, tirante hacia dos colitas altas
rg=np.random.default_rng(31);U=lambda a,b_:rg.uniform(a,b_)
TI={}
for sg in(-1,1):
    q,n=surf(np.array([sg*1.2,8.95,-.42]));TI[sg]=q+n*.10
    jp['tail'+('L' if sg>0 else 'R')]=TI[sg]
print('colitas',TI)
it=[cap((.09,.13))]
for p in roots(230,lambda p:True,33,.115):
    sg=1 if p[0]>=0 else -1;tg=TI[sg];D=np.linalg.norm(tg-p)
    if D<.18:continue
    it.append(lock(p,lambda q,n_,tg=tg:(tg-q)+np.array([0,.08,0]),min(D*.97,1.3)/np.clip((p[1]-8.5)/.45,.4,1),U(.10,.13),lambda s:.11+.05*np.sin(np.pi*s),seg=8,thick=.42))
def fz(x,y):  # frente de la cara
    c=[V[i,2] for i in body if abs(V[i,0]-x)<.09 and abs(V[i,1]-y)<.09 and V[i,2]>.6];return max(c) if c else 1.0
for k in range(17):  # flequillo
    x0=-.50+1.0*k/16;x1=x0*1.18+U(-.02,.02);yb=8.66-.16*abs(x1)**1.5+U(-.03,.02);y0_=9.20-.10*abs(x0)
    it.append(path([[x0*.55,y0_+.10,fz(x0*.55,y0_)-.12],[x0*.85,y0_-.05,fz(x0*.85,y0_-.05)+.11],[x1,8.86,fz(x1,8.86)+.14],[x1,yb,fz(x1,yb)+.055]],U(.085,.10),lambda c:[c[0]*.4,.25,1],.45,NS=5,tip=.25,root=.45))
for sg in(-1,1):  # mechones sueltos junto a la cara
    for m in range(3):
        x=sg*(.70+.03*m);it.append(path([[sg*.62,8.98,.95-.05*m],[x+sg*.06,8.60,.98-.08*m],[x+sg*.10,8.10,.92-.08*m],[x+sg*.02,7.55+.12*m,.90-.06*m]],.07,lambda c,sg=sg:[sg,0,.3],.45,NS=5,tip=.1,root=.5))
P=[];T=[];W_=[];o=0
def add(items,bone):
    global o
    for p,t in items:
        P.append(p);T.append(np.array(t)+o);o+=len(p);q=np.zeros((len(p),len(B)));q[:,B.index(bone)]=1;W_.append(q)
add(it,'head')
for sg in(-1,1):
    t0=TI[sg];tl=[];out=np.array([sg,0,-.25])
    for k in range(24):
        a_=2*np.pi*k/24;ro=.10+.13*(k%3)/2;ox,oz=np.cos(a_)*ro,np.sin(a_)*ro;L=U(2.0,2.45);ph=.10*np.sin(a_*2)
        tl.append(path([t0+[ox*.4,oz*.3,oz*.5],t0+out*.26+[ox*1.1,.10+oz*.5,oz],t0+out*.50+[ox*1.8,-.40,oz*1.9],t0+out*.60+[ox*2.0,-1.05,oz*2.2+ph],t0+out*.52+[ox*1.5,-1.6,oz*1.6-ph],t0+out*.62+[ox*.7,-L,oz*.8]],U(.13,.16),lambda c,t0=t0,out=out:(c-t0-out*.5)*[1,0,1]+out*.02,.6,tip=.08,root=.4))
    add(tl,'tailL' if sg>0 else 'tailR')
put('hair_colitas',np.vstack(P),np.vstack(W_),np.vstack(T));COL['hair']=HA;BIAS['hair']=.008
# moños
bw=[];bk=[]
for sg in(-1,1):
    t0=TI[sg];o_=np.array([sg*.80,.45,.12]);o_/=np.linalg.norm(o_);sx=np.cross([0,1,0],o_);sx/=np.linalg.norm(sx);uy=np.cross(o_,sx);c=t0+o_*.24+np.array([0,.06,.05])
    fr=np.array([0,.25,1.]);sx=fr-o_*(fr@o_);sx/=np.linalg.norm(sx);uy=np.cross(o_,sx);uy*=np.sign(uy[1]) or 1
    for d in(-1,1):
        ax_=sx*d
        lp=[]
        for a_ in np.linspace(0,2*np.pi,15):  # lazo: cinta que va y vuelve
            r_=.74*np.sin(a_/2)**.8 if 0<a_<2*np.pi else 0;h_=np.sin(a_)*.17;cc=c+ax_*r_+o_*(h_+.05);wd=.12+.27*np.sin(a_/2)**1.2
            lp.append([cc+uy*wd,cc+uy*wd+o_*.03,cc-uy*wd+o_*.03,cc-uy*wd])
        p_,t_=tube(lp);bw.append((np.vstack([p_,p_]),np.vstack([t_,t_[:,::-1]+len(p_)])))
        bw.append(path([c+o_*.08,c+ax_*.20+o_*.16-uy*.40,c+ax_*.34+o_*.16-uy*.92],.13,lambda q,o_=o_:o_,.25,NS=5,tip=.8,root=.6))
    p_,t_=ball(np.zeros(3),1.,10);bk.append((p_*.17+c+o_*.07,t_))
rigid('bow',bw,'head',RD,.010);rigid('knot',bk,'head',WH_,.012)
# pompones
for s,sg in(('L',1),('R',-1)):
    kn=(jp['d21'+s]+jp['d51'+s])/2;nr=np.cross(jp['kn2'+s]-jp['kn5'+s],jp['tip'+s]-jp['hand'+s]);nr/=np.linalg.norm(nr)
    if nr[0]*sg>0:nr=-nr  # hacia la palma
    c=kn+nr*.28;ps=([],[])
    NQ=260
    for k in range(NQ):
        z=1-2*(k+.5)/NQ;f=k*2.39996;d=np.array([np.sqrt(1-z*z)*np.cos(f),z,np.sqrt(1-z*z)*np.sin(f)]);d=d+rg.normal(0,.13,3);d/=np.linalg.norm(d);L=U(.90,1.16);sd=np.cross(d,rg.normal(0,1,3));sd/=np.linalg.norm(sd);x_=np.cross(d,sd);wd=.085;P_=[]
        for u,b0 in((.12,0),(.55,.05),(.85,.14),(1.,.27)):cc=c+d*L*u+sd*b0-np.array([0,.10*u*u,0]);P_+=[cc-x_*wd*(.6+.5*u),cc+x_*wd*(.6+.5*u)]
        t_=np.array([[2*m,2*m+1,2*m+2] for m in range(3)]+[[2*m+1,2*m+3,2*m+2] for m in range(3)]);P_=np.array(P_);ps[k*7//2%2].append((np.vstack([P_,P_]),np.vstack([t_,t_[:,::-1]+8])))
    rigid('pomr'+s,ps[0],'fing'+s,RD,.0);rigid('pomw'+s,ps[1],'fing'+s,'#ffffff',.0)
