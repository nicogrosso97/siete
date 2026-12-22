# Coach energético: gorra, musculosa deportiva, short, zapatillas, muñequeras, silbato y cronómetro
TQ='#12a89d';NV='#1d2740';WT='#f7f7f4';OR='#ff6a2b';RD='#ff3b2f'
aw=lambda W3:W3[:,[B.index(x+s) for x in('uarm','farm','hand','fing')for s in 'LR']].sum(1)
S2=smooth(SM,tf,tv,5);n2=normals(S2,tf);taper=np.clip(.45+neckv(SM)/.9,.45,1)
nk=lambda P:(6.22-np.clip(P[:,2]-.1,0,2)*.52+np.maximum(0,np.abs(P[:,0])-.35)*1.05)-P[:,1]
P0=S2+n2*((.16+.07*np.clip((2.6-V[:,1])/1.6,0,1))*taper)[:,None]
P2,W2,T=clip(P0,wt,TT,.36-aw(wt));P2,W2,T=clip(P2,W2,T,P2[:,1]-.95);P2,W2,T=clip(P2,W2,T,nk(P2)-.03);part('shirt',P2,W2,T,TQ,.018)
Pt,Wt,Tt=sub(S2+n2*((.195+.07*np.clip((2.6-V[:,1])/1.6,0,1))*taper)[:,None],wt,TT);pcs=[]
a,b_,t=clip(Pt,Wt,Tt,nk(Pt));pcs.append(clip(a,b_,t,.18-nk(a)))
a,b_,t=clip(Pt,Wt,Tt,.40-aw(Wt));pcs.append(clip(a,b_,t,aw(b_)-.25))
multi('trimv',pcs,NV,.026)
# franja diagonal en el pecho
tc=[t for t in TT if all(S2[i,2]>.15 and 1.6<S2[i,1]<6.0 and aw(wt)[i]<.36 for i in t)];Pn,Wn,Tn=S2+n2*((.205+.07*np.clip((2.6-V[:,1])/1.6,0,1))*taper)[:,None],wt,tc
for _ in range(2):Pn,Wn,Tn=sub(Pn,Wn,Tn)
pcs=[]
for o_,h_ in((0,.17),(-.42,.09)):
    f=lambda P,o_=o_,h_=h_:np.minimum(h_-np.abs((P[:,1]-3.95-o_)-.42*P[:,0]),np.minimum(1.60-np.abs(P[:,0]),P[:,2]-.25));pcs.append(clip(Pn,Wn,Tn,f(Pn)))
multi('num',pcs,WT,.024)
# short suelto con vivo
fl=np.clip((.9-V[:,1])/3.2,0,1);Pk=S2+n2*(.13+.20*fl)[:,None]
P2,W2,T=clip(Pk,wt,TT,1.75-Pk[:,1]);P2,W2,T=clip(P2,W2,T,legval(P2,W2,.70));part('shorts',P2,W2,noarm(T,W2),NV,.012)
Ps,Ws,Ts=sub(S2+n2*(.15+.20*fl)[:,None],wt,noarm(TT,wt));a,b_,t=clip(Ps,Ws,Ts,legval(Ps,Ws,.70));a,b_,t=clip(a,b_,t,.08-legval(a,b_,.70));part('trimh',a,b_,t,TQ,.016)
# medias y zapatillas
fs=smooth(SM,tf,tv&(V[:,1]<-4.5),6);fn_=normals(fs,tf);P2,W2,T=clip(fs+fn_*.09,wt,TT,-6.05-fs[:,1]);part('sock',P2,W2,T,WT,.010)
for k,c_,bi in(('shoe',OR,.016),('sole',WT,.020)):
    P3,W3,T3=SHOES[k];part(k,P3,W3,[list(x) for x in T3],c_,bi)
# piel
inside=((ar<.22)&(nk(V)>.28)&(V[:,1]>1.0))|((V[:,1]<=1.2)&(legval(V,w,.60)>0)&(ar<.2))|(V[:,1]<-6.5)
part('skin',V,w,[t for t in BT if not all(inside[i] for i in t)],'#c08258')
for k,v in keep.items():parts[k]=v
def bf_(P):
    x=np.abs(P[:,0])-.30;yc=8.58+.03*x-.10*np.clip(x/.25,0,1)**2;return np.minimum(.055*(1-.45*np.clip(x/.25,0,1))-np.abs(P[:,1]-yc),.23-np.abs(x-.02))
brows(bf_,.03,'#22160f')
mp_,mt_=ball(np.array([0,0,0]),1.,12);rigid('mouth',[(mp_*[.25,.08,.13]+[0,7.50,1.33],mt_)],'head','#3a1512')
style('corto',[cap((.05,.07))]);COL['hair']='#22160f';BIAS['hair']=.006
# gorra
yb=lambda P:8.36+np.clip((P[:,2]+.9)/2.2,0,1.1)*.46
hs=smooth(V,bf,(V[:,1]>7.6)&(w[:,hd]>.5),7);hn=normals(hs,bf);e_=np.clip((V[:,1]-8.3)/.6,0,1);front=np.clip((V[:,2]-.3)/.8,0,1)
Pg=hs+hn*(.125+.02*e_+.07*e_*front*np.clip((9.75-V[:,1])/.5,0,1))[:,None]+np.array([0,.03,0])*np.clip((V[:,1]-8.7)/.6,0,1)[:,None];Tg=[t for t in BT if V[t][:,1].min()>7.9 and w[t][:,hd].min()>.9]
Pg,Wg,Tg=sub(Pg,w,Tg);P2,W2,T=clip(Pg,Wg,Tg,Pg[:,1]-yb(Pg));keepT=T;part('cap',P2,W2,keepT,WT,.014)
a,b_,t=clip(Pg+0,Wg,Tg,Pg[:,1]-yb(Pg)+.01);a,b_,t=clip(a,b_,t,.10-(a[:,1]-yb(a)));part('trimg',a,b_,t,RD,.020)
kq=P2[np.unique(np.array(keepT))];tp_=kq[kq[:,1]>kq[:,1].max()-.05];rigid('capb',[ball(np.array([0,kq[:,1].max()-.02,tp_[:,2].mean()]),.075,9)],'head',RD,.016)
# visera curva
kg=P2[np.unique(np.array(keepT))];ins=[];ot=[]
AN=np.radians(np.linspace(-56,56,29))
for f in AN:
    d=np.array([np.sin(f),0,np.cos(f)]);q=kg[np.abs(kg[:,1]-yb(kg)-.05)<.12]-[0,0,.35];qa=np.arctan2(q[:,0],q[:,2]);m=np.abs(qa-f)<.12;r_=(q[m][:,[0,2]]@d[[0,2]]).max() if m.any() else 1.0
    p=np.array([0,0,.35])+d*(r_-.05);p[1]=yb(p[None])[0]+.05;ins.append(p);k=np.cos(f*90/56)**.6 if abs(f)<np.radians(55.9) else 0;q2=p+np.array([d[0]*.10,0,0])+np.array([0,-.15*k-.10*np.sin(f)**2*k,.66*k]);ot.append(q2)
ins,ot=np.array(ins),np.array(ot);rows=[]
for u in np.linspace(0,1,7):
    g=ins*(1-u)+ot*u;g[:,1]+=.05*np.sin(np.pi*u)-.10*(np.abs(np.sin(AN))**2)*u*np.clip((np.radians(56)-np.abs(AN))/.35,0,1);rows.append(g)
R1=np.array(rows);n_=len(AN);Pq=np.vstack([R1.reshape(-1,3),R1.reshape(-1,3)-[0,.055,0]]);Tq=[];o=7*n_
for a_ in range(6):
    for k in range(n_-1):
        i0=a_*n_+k;Tq+=[[i0,i0+n_,i0+1],[i0+1,i0+n_,i0+n_+1],[o+i0,o+i0+1,o+i0+n_],[o+i0+1,o+i0+n_+1,o+i0+n_]]
for k in range(n_-1):i0=6*n_+k;Tq+=[[i0,o+i0,i0+1],[i0+1,o+i0,o+i0+1]]
Tq=np.array(Tq);v=Pq[Tq[0]]
if np.cross(v[1]-v[0],v[2]-v[0])[1]<0:Tq=Tq[:,::-1]
rigid('capv',[(Pq,Tq)],'head',RD,.010)
# 7 de la gorra
tc=[t for t in Tg if all(Pg[i,2]>.7 and Pg[i,1]>8.7 for i in t)];Pn,Wn,Tn=Pg+np.array([0,.0,.03]),Wg,tc
for _ in range(2):Pn,Wn,Tn=sub(Pn,Wn,Tn)
def sv(P):
    x,y=P[:,0],P[:,1];c=9.10;tp=np.minimum(.05-np.abs(y-c-.17),.17-np.abs(x));A_=np.array([.135,c+.20]);B_=np.array([-.05,c-.24]);d=B_-A_;L=np.linalg.norm(d);d/=L;u=(x-A_[0])*d[0]+(y-A_[1])*d[1];q=np.abs((x-A_[0])*d[1]-(y-A_[1])*d[0]);return np.maximum(tp,np.minimum(.055-q,np.minimum(u,L-u)))
a,b_,t=clip(Pn,Wn,Tn,sv(Pn));part('capn',a,b_,t,NV,.022)
# muñequeras
def cuff(s,u0,u1,o_):
    a_,b0=jp['farm'+s],jp['hand'+s];d=b0-a_;L=np.linalg.norm(d);d/=L;x_=np.cross(d,[0,0,1.]);x_/=np.linalg.norm(x_);y_=np.cross(d,x_);m=np.where(w[:,B.index('farm'+s)]>.4)[0];rs=[]
    for u,o in((u0,o_*.3),(u0+.015,o_),(u1-.015,o_),(u1,o_*.3)):
        c=a_+d*L*u;r_=[]
        for q in np.linspace(0,2*np.pi,24,endpoint=False):
            e=x_*np.cos(q)+y_*np.sin(q);k=m[np.abs((V[m]-a_)@d/L-u)<.08];r_.append(c+e*(((V[k]-c)@e).max()+o))
        rs.append(r_)
    p_,t_=tube(rs);v=p_[t_];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);cc=a_+np.outer((v.mean(1)-a_)@d,d);return p_,(t_[:,::-1] if (n*(v.mean(1)-cc)).sum()<0 else t_)
for s in 'LR':rigid('cuff'+s,[cuff(s,.76,.93,.085)],'farm'+s,WT if s=='L' else RD,.008)
# silbato con cordón
ii=np.where(tv)[0];kb=cKDTree(P0[ii]);kv=cKDTree(V[np.unique(np.array(BT))]);bu=np.unique(np.array(BT))
def push(p,g):
    p=np.array(p,float)
    for _ in range(3):
        for kt_,PP,NN in((kb,P0[ii],n2[ii]),(kv,V[bu],bn[bu])):
            d_,i=kt_.query(p,4);s_=PP[i].mean(0);n=NN[i].mean(0);n/=np.linalg.norm(n);h=(p-s_)@n
            if h<g:p=p+n*(g-h)
    return p
cy=lambda a_:6.85-2.1*(.5+.5*np.cos(a_))**1.25
kf_=kv;gz=lambda p,g:(lambda i:p+(lambda n:n*max(0,g-(p-V[bu][i].mean(0))@n))((lambda n:n/np.linalg.norm(n))(bn[bu][i].mean(0))))(kf_.query(p,5)[1])
pts=[np.array([.62*np.sin(a_)*(1-.25*(.5+.5*np.cos(a_))),cy(a_),-.05+.85*np.cos(a_)]) for a_ in np.linspace(0,2*np.pi,61)][:-1]
gg=lambda p:.26 if p[1]<6.0 else .13
for _ in range(30):
    pts=[gz(p,gg(p)) for p in pts];pts=[.5*pts[i]+.25*pts[i-1]+.25*pts[(i+1)%60] for i in range(60)]
pts=[gz(p,gg(p)) for p in pts];pts=[.5*pts[i]+.25*pts[i-1]+.25*pts[(i+1)%60] for i in range(60)];pts.append(pts[0])
rigid('cord',[path(pts,.034,lambda c:[c[0],0,c[2]+.01],1,NS=6,tip=1,root=1)],'chest',RD,.024)
wc=push([.02,pts[0][1]-.20,1.6],.14)
def cyl(c,ax,r_,h_,n_=20):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);ux=np.cross([.1,1.,.2],ax);ux/=np.linalg.norm(ux);uy=np.cross(ax,ux);rs=[]
    for rr,z_ in((.001,-h_/2),(r_,-h_/2),(r_,h_/2),(.001,h_/2)):rs.append([c+ux*np.cos(q)*rr+uy*np.sin(q)*rr+ax*z_ for q in np.linspace(0,2*np.pi,n_,endpoint=False)])
    p_,t_=tube(rs);p_=p_[t_].reshape(-1,3);t_=np.arange(len(p_)).reshape(-1,3);v=p_[t_];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);fl_=(n*(v.mean(1)-c)).sum(1)<0;t_[fl_]=t_[fl_][:,::-1];return p_,t_
rigid('whistle',[cyl(wc,[0,0,1],.15,.20),box(wc+[-.19,.085,0],[.34,.12,.18]),cyl(wc+[.0,.17,0],[1,0,0],.05,.05,12)],'chest','#ffc83a',.028)
# cronómetro en la mano izquierda
s='L';kn=(jp['d21L']+jp['d51L'])/2;nr=np.cross(jp['kn2L']-jp['kn5L'],jp['tipL']-jp['handL']);nr/=np.linalg.norm(nr)
if nr[0]>0:nr=-nr
fw_=jp['tipL']-jp['handL'];fw_/=np.linalg.norm(fw_);nr=nr-fw_*(nr@fw_);nr/=np.linalg.norm(nr);sx=np.cross(nr,fw_)
c0=kn*.62+jp['handL']*.38
th=w_full[:,[B.index(f'd1{p}L') for p in(1,2,3)]].sum(1);hv_=np.where((w[:,[B.index('handL'),B.index('fingL')]].sum(1)>.6)&(th<.25))[0]
near=hv_[(np.abs((V[hv_]-c0)@fw_)<.34)&(np.abs((V[hv_]-c0)@sx)<.30)];hp=((V[near]-c0)@nr).max();c=c0+nr*(hp+.05)
rigid('pomA',[cyl(c,nr,.33,.12,30),cyl(c+fw_*.39,fw_,.06,.13,14),cyl(c+(fw_*.72+sx*.69)*.36,fw_*.72+sx*.69,.04,.08,10)],'handL','#30343c',.004);rigid('pomB',[cyl(c+nr*.055,nr,.265,.04,30)],'handL','#ffffff',.008)
rigid('pomC',[path([c+nr*.09,c+nr*.09+(fw_*.75+sx*.5)*.11,c+nr*.09+(fw_*.75+sx*.5)*.22],.024,lambda q:nr,.4,NS=5,tip=1,root=1),cyl(c+nr*.085,nr,.036,.03,12)],'handL',RD,.012)
rs=[]  # correa elástica alrededor de la mano
for u,o_ in((-.13,.0),(-.12,.035),(.12,.035),(.13,.0)):
    cc=c0+fw_*u;k=hv_[np.abs((V[hv_]-cc)@fw_)<.13];m_=V[k].mean(0);m_=m_-fw_*((m_-cc)@fw_);rs.append([m_+(sx*np.cos(q)+nr*np.sin(q))*(((V[k]-m_)@(sx*np.cos(q)+nr*np.sin(q))).max()+o_) for q in np.linspace(0,2*np.pi,28,endpoint=False)])
p_,t_=tube(rs);v=p_[t_];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);cc=c0+np.outer((v.mean(1)-c0)@fw_,fw_);rigid('pomD',[(p_,t_[:,::-1] if (n*(v.mean(1)-cc)).sum()<0 else t_)],'handL','#30343c',.004)
