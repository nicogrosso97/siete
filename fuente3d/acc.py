# Accesorios del muñeco (se ganan con medallas). Lo ejecuta build.py antes de exportar.
hf=open('hair_f.py').read();exec(hf[:hf.index("def back(")])
jp['o0']=np.zeros(3)
def acc(name,P,WW,T,col,bias):
    n='acc_'+name;put(n,np.asarray(P),np.asarray(WW),T);COLX[n]=col;BIASX[n]=bias
def rig(name,items,bone,col,bias):
    P=[];T=[];o=0
    for p,t in items:P.append(p);T.append(np.array(t)+o);o+=len(p)
    P=np.vstack(P);q=np.zeros((len(P),len(B)));q[:,B.index(bone)]=1;acc(name,P,q,np.vstack(T),col,bias)
def tube(rs):
    rs=np.array(rs);N_=rs.shape[1];P=rs.reshape(-1,3);T=[]
    for a in range(len(rs)-1):
        for k in range(N_):
            i0=a*N_+k;i1=a*N_+(k+1)%N_;T+=[[i0,i1,i0+N_],[i1,i1+N_,i0+N_]]
    return P,np.array(T)
def outw(p,t,cen):
    v=p[t];n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);return p,(t[:,::-1] if (n*(v.mean(1)-cen(v.mean(1)))).sum()<0 else t)
N=56;C0=np.array([0,0,.42]);FA=2*np.pi*np.arange(N)/N
def ring(y,off):
    R_=[]
    for i,f in enumerate(FA):
        e=np.array([np.sin(f),0,np.cos(f)]);b0=C0+e*[.78,1,.98];b0[1]=y(f);s,n=surf(b0);h=n*[1,0,1];h/=np.linalg.norm(h);s=s+h*off;s[1]=y(f);R_.append(s)
    return np.array(R_)
hc=lambda m:m*[0,1,0]+[0,0,.2]
# vincha
tl_=lambda f:8.70+.05*np.cos(f)
q=[ring(lambda f:tl_(f)-.10,.13),ring(lambda f:tl_(f)-.09,.245),ring(lambda f:tl_(f)+.09,.265),ring(lambda f:tl_(f)+.10,.13)]
rig('vincha_1',[outw(*tube(q),hc)],'head','#f7f7f4',.016)
q=[ring(lambda f:tl_(f)-.03,.255),ring(lambda f:tl_(f)+.03,.268)];rig('vincha_2',[outw(*tube(q),hc)],'head','#ff3b2f',.019)
# gorra (la misma del Coach energético)
wf=w
yb=lambda P:8.36+np.clip((P[:,2]+.9)/2.2,0,1.1)*.46
hs=smooth(V,bf,(V[:,1]>7.6)&(w[:,hd]>.5),7);hn=normals(hs,bf);e_=np.clip((V[:,1]-8.3)/.6,0,1);front=np.clip((V[:,2]-.3)/.8,0,1)
Pg=hs+hn*(.125+.02*e_+.07*e_*front*np.clip((9.75-V[:,1])/.5,0,1))[:,None]+np.array([0,.03,0])*np.clip((V[:,1]-8.7)/.6,0,1)[:,None]
Tg=[t for t in BT if V[t][:,1].min()>7.9 and w[t][:,hd].min()>.9];Pg,Wg,Tg=sub(Pg,w,Tg);P2,W2,T=clip(Pg,Wg,Tg,Pg[:,1]-yb(Pg));acc('gorra_1',P2,W2,T,'#f7f7f4',.014);kg=P2[np.unique(np.array(T))]
a,b_,t=clip(Pg,Wg,Tg,Pg[:,1]-yb(Pg)+.01);a,b_,t=clip(a,b_,t,.10-(a[:,1]-yb(a)));acc('gorra_2',a,b_,t,'#ff3b2f',.020)
tp_=kg[kg[:,1]>kg[:,1].max()-.05];rig('gorra_3',[ball(np.array([0,kg[:,1].max()-.02,tp_[:,2].mean()]),.075,9)],'head','#ff3b2f',.016)
ins=[];ot=[];AN=np.radians(np.linspace(-56,56,29))
for f in AN:
    d=np.array([np.sin(f),0,np.cos(f)]);q=kg[np.abs(kg[:,1]-yb(kg)-.05)<.12]-[0,0,.35];qa=np.arctan2(q[:,0],q[:,2]);m=np.abs(qa-f)<.12;r_=(q[m][:,[0,2]]@d[[0,2]]).max() if m.any() else 1.0
    p=np.array([0,0,.35])+d*(r_-.05);p[1]=yb(p[None])[0]+.05;ins.append(p);k=np.cos(f*90/56)**.6 if abs(f)<np.radians(55.9) else 0;ot.append(p+np.array([d[0]*.10,0,0])+np.array([0,-.15*k-.10*np.sin(f)**2*k,.66*k]))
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
rig('gorra_capv',[(Pq,Tq)],'head','#ff3b2f',.010)
tc=[t for t in Tg if all(Pg[i,2]>.7 and Pg[i,1]>8.7 for i in t)];Pn,Wn,Tn=Pg+np.array([0,.0,.03]),Wg,tc
for _ in range(2):Pn,Wn,Tn=sub(Pn,Wn,Tn)
def sv(P):
    x,y=P[:,0],P[:,1];c=9.10;tp=np.minimum(.05-np.abs(y-c-.17),.17-np.abs(x));A_=np.array([.135,c+.20]);B_=np.array([-.05,c-.24]);d=B_-A_;L=np.linalg.norm(d);d/=L;u=(x-A_[0])*d[0]+(y-A_[1])*d[1];q=np.abs((x-A_[0])*d[1]-(y-A_[1])*d[0]);return np.maximum(tp,np.minimum(.055-q,np.minimum(u,L-u)))
a,b_,t=clip(Pn,Wn,Tn,sv(Pn));acc('gorra_5',a,b_,t,'#1d2740',.022)
# corona
yc=lambda f:8.98+.03*np.cos(f);zig=np.array([abs((k%8)-4)/4 for k in range(N)])**1.0
b0=ring(yc,.36);bi=ring(yc,.29);tp=b0.copy();ti=bi.copy();out=(b0-C0)*[1,0,1];out/=np.linalg.norm(out,axis=1,keepdims=True)
for R_ in(tp,ti):R_[:,1]+=.24+.34*zig;R_+=out*(.05+.05*zig)[:,None]
rig('corona_1',[outw(*tube([bi,b0,tp]),hc),(lambda p,t:(p,t[:,::-1]))(*outw(*tube([bi,ti,tp]),hc))],'head','#f2b632',.014)
g1=[];g2=[]
for k in range(N):
    if k%8==0:g1.append(ball(tp[k]+[0,.03,0],.055,8))
    if k%8==4:g2.append(ball(b0[k]+out[k]*.03+[0,.13,0],.065,8))
rig('corona_2',g1,'head','#fff0b8',.016);rig('corona_3',g2,'head','#d3202f',.018)
# lentes de sol
gl=[];ln=[];zg=1.68;yg=8.19
for sg_ in(-1,1):
    c=np.array([sg_*.315,yg,zg-.01]);tl2=np.array([sg_*.16,-.06,1.]);tl2/=np.linalg.norm(tl2);u_=np.cross([0,1,0],tl2);u_/=np.linalg.norm(u_);v_=np.cross(tl2,u_);sh=[]
    for q in np.linspace(0,2*np.pi,33)[:-1]:
        cx,sy=np.cos(q),np.sin(q);x=np.sign(cx)*abs(cx)**.62*.255;y=np.sign(sy)*abs(sy)**.62*(.165+.02*(x*sg_>0)*1);y+=.03*(x*sg_/.25)*(sy>0);sh.append((x,y))
    rs=[[c+(u_*x+v_*y)*(1+.11*np.cos(a))+tl2*.028*np.sin(a) for a in np.linspace(0,2*np.pi,7)[:-1]] for x,y in sh];rs.append(rs[0]);p_,t_=tube(rs);gl.append(fix(p_,t_,np.array(rs[0]).mean(0),t_[0]))
    Pq=np.array([c]+[c+u_*x+v_*y for x,y in sh]);Tq=np.array([[0,1+i,1+(i+1)%32] for i in range(32)]);v3=Pq[Tq[0]]
    if np.cross(v3[1]-v3[0],v3[2]-v3[0])@tl2<0:Tq=Tq[:,::-1]
    ln.append((Pq,Tq));gl.append(path([[sg_*.56,yg+.09,zg-.08],[sg_*.74,yg+.09,1.28],[sg_*.82,yg+.07,.75],[sg_*.82,yg+.0,.42]],.036,lambda c:[0,1,0],1,NS=6,tip=1,root=1))
gl.append(path([[-.09,yg+.07,zg+.03],[0,yg+.095,zg+.07],[.09,yg+.07,zg+.03]],.030,lambda c:[0,0,1],1,NS=6,tip=1,root=1))
rig('lentes_1',gl,'head','#16181d',.016);rig('lentes_2',ln,'head','#1b2a3c',.013)
# antifaz
def mk(P):
    x=np.abs(P[:,0]);y0_=8.25+.10*np.clip((x-.35)/.4,0,1);h=.135+.145*np.exp(-((x-.33)/.20)**2);m_=np.minimum(h-np.abs(P[:,1]-y0_),P[:,2]-.62+.6*np.abs(P[:,1]-8.33));e=((x-.305)/.185)**2+((P[:,1]-8.215)/.115)**2;return np.minimum(m_,(e-1)*.09)
tm=[t for t in BT if all(V[i,2]>.35 and 7.75<V[i,1]<8.75 for i in t) and np.mean(((np.abs(V[t][:,0])-.305)/.15)**2+((V[t][:,1]-8.215)/.09)**2)>.9 and bn[t].mean(0)@(V[t].mean(0)-[0,8.2,.1])>0];P1,W1=V+bn*.035,w
P1,W1,tm=sub(P1,W1,tm)
P2,W2,T=clip(P1,W1,tm,mk(P1));acc('antifaz_1',P2,W2,T,'#101d4d',.012)
# muñequeras
for s,c_ in(('L','#ff3b2f'),('R','#f7f7f4')):
    a_,b0=jp['farm'+s],jp['hand'+s];d=b0-a_;L=np.linalg.norm(d);d/=L;x_=np.cross(d,[0,0,1.]);x_/=np.linalg.norm(x_);y_=np.cross(d,x_);m=np.where(w[:,B.index('farm'+s)]>.4)[0];rs=[]
    for u,o in((.76,.03),(.775,.085),(.915,.085),(.93,.03)):
        c=a_+d*L*u;r_=[]
        for q in np.linspace(0,2*np.pi,24,endpoint=False):
            e=x_*np.cos(q)+y_*np.sin(q);k=m[np.abs((V[m]-a_)@d/L-u)<.08];r_.append(c+e*(((V[k]-c)@e).max()+o))
        rs.append(r_)
    rig('mun_'+s,[outw(*tube(rs),lambda m_,a_=a_,d=d:a_+np.outer((m_-a_)@d,d))],'farm'+s,c_,.008)
