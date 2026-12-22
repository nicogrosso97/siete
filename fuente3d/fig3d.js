import {CylinderGeometry,BoxGeometry,WebGLRenderer,Scene,PerspectiveCamera,Group,Bone,Skeleton,SkinnedMesh,Mesh,BufferGeometry,BufferAttribute,MeshStandardMaterial,HemisphereLight,DirectionalLight,CircleGeometry,ShadowMaterial,Vector3,Quaternion,Matrix4,Euler,PCFShadowMap,DoubleSide,SRGBColorSpace} from 'three';
const V=(x,y,z)=>new Vector3(x,y,z),R=Math.PI/180,mix=(a,b,t)=>a+(b-a)*t;
const rot=(x=0,y=0,z=0)=>new Quaternion().setFromEuler(new Euler(x*R,y*R,z*R,'YXZ'));
const basis=(d,h)=>{const y=d.clone().normalize(),z=h.clone().addScaledVector(y,-h.dot(y)).normalize(),x=y.clone().cross(z);return new Quaternion().setFromRotationMatrix(new Matrix4().makeBasis(x,y,z))};
const turn=(d0,h0,d1,h1)=>basis(d1,h1).multiply(basis(d0,h0).invert());
export const COLORS={skin:0xe0a57c,shirt:0xff3b2f,shorts:0x27324d,sock:0xf4f4f4,shoe:0x2f3542,sole:0xffffff,hair:0x3d2517,brow:0x3d2517};

/* ---------- posturas: cada ejercicio es una función de t (0 a 1) ---------- */
const arm=(abd,fwd,bend)=>({abd,fwd,bend});
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},sin=Math.sin,PI=Math.PI;
const mir=P=>{const f=v=>v&&[-v[0],v[1],v[2]],arm=a=>{if(!a)return a;if(a.hipAt||a.head)return a;const o={...a};for(const k of ['at','pole','fing','palm','dir','ch','fing2','palm2'])if(a[k])o[k]=f(a[k]);return o},ft=a=>a&&{...a,at:f(a.at),yaw:-(a.yaw||0),an:f(a.an),pole:f(a.pole)},lg=a=>a&&{...a,w:f(a.w),k:f(a.k)},eu=v=>v&&[v[0],-v[1],-v[2]];
  return {...P,hip:f(P.hip),hipR:eu(P.hipR),spine:eu(P.spine),neck:eu(P.neck),armL:arm(P.armR),armR:arm(P.armL),footL:ft(P.footR),footR:ft(P.footL),legL:lg(P.legR),legR:lg(P.legL),roll:-(P.roll||0),sx:-(P.sx||0)}};
const alt=f=>p=>p<.5?f(p*2):mir(f(p*2-1)),stand=(x,s)=>({at:[x*s,0,.12],yaw:10*s,pitch:0});
/* pose(t,J): t va y viene de 0 a 1. Con cyc:true, t recorre la vuelta entera de 0 a 1. */
export const MOVES={
 jj:{s:1.1,view:[0,8],dist:5.1,y:1.06,pose(t,J){const w=mix(.10,.36,t),up=.07*sin(PI*t),a=arm(mix(10,158,t),4,mix(14,26,t)),pi=12+22*sin(PI*t);
   return {hip:[0,J.hipY-.015-mix(.0,.055,t)+up,0],hipR:[2,0,0],spine:[2,0,0],neck:[-2,0,0],armL:a,armR:a,footL:{at:[w,up,.12],yaw:14,pitch:pi},footR:{at:[-w,up,.12],yaw:-14,pitch:pi}}}},
 squat:{s:2.4,view:[52,8],dist:4.5,y:.90,pose(t,J){const a=arm(mix(8,10,t),mix(4,86,t),mix(12,6,t));
   return {hip:[0,mix(J.hipY-.012,.50,t),mix(0,-.27,t)],hipR:[mix(1,38,t),0,0],spine:[mix(2,-4,t),0,0],neck:[mix(-2,-24,t),0,0],armL:a,armR:a,footL:{at:[.17,0,.10],yaw:16,pitch:0},footR:{at:[-.17,0,.10],yaw:-16,pitch:0},knee:[.42,0,1]}}},
 push:{s:2.2,view:[62,14],dist:4.6,y:.36,z:.05,pose(t){const h=x=>({at:[x,.062,.555],pole:[.8*Math.sign(x),.25,-.75],fing:[.12*Math.sign(x),-.1,1],palm:[0,-1,-.1]});return {plank:mix(.545,.215,t),z:-.78,neck:[-22,0,0],armL:h(.30),armR:h(-.30)}}},
 wall:{s:4,view:[56,8],dist:4.3,y:.80,prop:'wall',pose(t){const a=arm(9,14,10);
   return {hip:[0,.525+.006*t,-.30],hipR:[-2,0,0],spine:[2+t,0,0],neck:[0,0,0],armL:a,armR:a,footL:{at:[.14,0,.27],yaw:6,pitch:0},footR:{at:[-.14,0,.27],yaw:-6,pitch:0},knee:[.1,.3,1]}}},
 crunch:{s:2.4,view:[70,16],dist:4.0,y:.28,pose(t){const h={head:[.115,.075,-.055],pole:[1,.0,-.1]};
   return {hip:[0,.105,.12],hipR:[-90,0,0],spine:[mix(2,46,t),0,0],neck:[mix(4,16,t),0,0],fit:false,armL:h,armR:h,footL:{at:[.13,0,.74],yaw:4,pitch:0},footR:{at:[-.13,0,.74],yaw:-4,pitch:0},knee:[.05,1,.3]}}},
 stepup:{s:5,cyc:true,view:[58,10],dist:5.7,y:1.0,z:.15,prop:'box',pose:(p,J)=>alt(q=>{const H=.36,D=.40,f=(u,d)=>{const e=ss(...u,q)*(1-ss(...d,q)),m=q<.5?sin(PI*Math.min(1,Math.max(0,(q-u[0])/(u[1]-u[0])))):sin(PI*Math.min(1,Math.max(0,(q-d[0])/(d[1]-d[0]))));return [e,m*m*.13]};
     const [l,ml]=f([.0,.2],[.76,.96]),[r,mr]=f([.24,.46],[.54,.74]),b=ss(.14,.42,q)*(1-ss(.56,.86,q)),sw=sin(2*PI*q);
     return {hip:[0,J.hipY-.012+b*H,b*D],hipR:[3+9*sin(PI*b),0,0],spine:[3,0,0],neck:[-4,0,0],armL:arm(8,-22*sw,40),armR:arm(8,22*sw,40),footL:{at:[.10,l**.6*H+ml,.12+l**1.8*D],yaw:6,pitch:18*ml/.13},footR:{at:[-.10,r**.6*H+mr,.12+r**1.8*D],yaw:-6,pitch:25*mr/.13}}})(p)},
 dips:{s:2.2,view:[62,10],dist:4.3,y:.62,z:.15,prop:'chair',pose(t){const h=x=>({at:[x,.475,-.235],pole:[.25*Math.sign(x),.1,-1],fing:[0,-.25,1],palm:[0,-1,-.25]});
   return {hip:[0,mix(.535,.29,t),mix(-.06,-.045,t)],hipR:[mix(-6,-2,t),0,0],spine:[4,0,0],neck:[-4,0,0],fit:false,armL:h(.215),armR:h(-.215),footL:{at:[.12,0,.80],yaw:6,pitch:0},footR:{at:[-.12,0,.80],yaw:-6,pitch:0},knee:[.08,1,.5]}}},
 plank:{s:4,view:[62,12],dist:4.8,y:.30,z:.08,pose(t){const h=x=>({at:[x*.8,.05,.80],pole:[.15*Math.sign(x),-1,-.25],fing:[-.1*Math.sign(x),0,1],palm:[0,-1,0]});return {plank:.315+.008*t,z:-.78,neck:[-16,0,0],armL:h(.21),armR:h(-.21)}}},
 knees:{s:.85,cyc:true,view:[48,8],dist:4.7,y:.98,pose(p,J){const c=sin(2*PI*p),l=Math.max(0,c)**1.6,r=Math.max(0,-c)**1.6,up=.035*Math.abs(c),f=(x,e)=>({at:[.09*x,.40*e+(e?0:up*.0),.12+.36*e],yaw:4*x,pitch:14*Math.abs(c)+8*e+16*sin(PI*Math.min(1,e))});
   return {hip:[0,J.hipY-.02+up,0],hipR:[2,0,0],spine:[3,8*c,0],neck:[-3,-8*c,0],armL:arm(10,8-46*c,88),armR:arm(10,8+46*c,88),footL:f(1,l),footR:f(-1,r)}}},
 lunge:{s:5,cyc:true,view:[62,8],dist:4.8,y:.86,z:.2,pose:(p,J)=>alt(q=>{const e=ss(.02,.26,q)*(1-ss(.72,.97,q)),b=ss(.12,.44,q)*(1-ss(.54,.84,q)),a=s=>({hipAt:[.205,.085,.0],pole:[1,.15,-.35]});
     return {hip:[0,mix(J.hipY-.012,.52,b),.31*Math.max(b,0)],hipR:[mix(1,4,b),0,0],spine:[1,0,0],neck:[-2,0,0],armL:a(),armR:a(),footL:{at:[.10,.10*sin(PI*e),.12+.62*e],yaw:4,pitch:-10*sin(PI*e)},footR:{at:[-.10,0,.12],yaw:-4,pitch:58*b}}})(p)},
 pushrot:{s:9.5,cyc:true,view:[48,16],dist:5.2,y:.56,pose:p=>alt(q=>{const d=ss(0,.17,q)*(1-ss(.17,.36,q)),r=ss(.40,.64,q)*(1-ss(.76,.98,q)),g=ss(0,.6,r),an=PI*r;
     const hand=(x)=>({at:[x,.062,.555],pole:[.8*Math.sign(x),.25,-.75],fing:[.12*Math.sign(x),-.1,1],palm:[0,-1,-.1]});
     return {plank:mix(mix(.545,.24,d),.755,r),roll:82*r,sx:-.21*r,z:-.78,neck:[-20*(1-r),35*r,0],armL:{...hand(.25),free:g,dir:[sin(an),-Math.cos(an),0]},armR:hand(-.25)}})(p)},
 side:{s:4,view:[66,10],dist:4.7,y:.48,pose:t=>({plank:.515+.008*t,roll:88,sx:0,z:-.78,neck:[0,0,0],armL:{at:[0,0,0],free:1,dir:[.03,1,0],pole:[-1,0,0],fing:[0,0,1],palm:[0,-1,0]},armR:{at:[.24,.05,.56],pole:[-.3,-1,0],fing:[1,0,.1],palm:[0,-1,0]}})}
};

/* ---- segunda tanda: 48 ejercicios ---- */
const lerpP=(a,b,t)=>{if(a===undefined)return b;if(b===undefined)return a;if(typeof a==='number')return a+(b-a)*t;if(Array.isArray(a))return a.map((v,i)=>v+(b[i]-v)*t);if(typeof a==='object'){const o={};for(const k in {...a,...b})o[k]=lerpP(a[k],b[k],t);return o}return a};
const keys=ks=>p=>{for(let i=1;i<ks.length;i++)if(p<=ks[i][0]){const [t0,a]=ks[i-1],[t1,b]=ks[i];return lerpP(a,b,ss(t0,t1,p))}return ks[ks.length-1][1]};
const mx=(a,b,t)=>({mix:[a,b,t]});
const curve=ks=>{const T=ks.map(k=>k[0]),n=T.length,ev=(v,i,h,u)=>{const f=v.find(x=>x!==undefined);if(typeof f==='number'){const d=j=>(v[j+1]-v[j])/(T[j+1]-T[j]),m=j=>{if(j<=0||j>=n-1)return 0;const a=d(j-1),b=d(j);return a*b<=0?0:2*a*b/(a+b)};const u2=u*u,u3=u2*u;return (2*u3-3*u2+1)*v[i]+(u3-2*u2+u)*h*m(i)+(-2*u3+3*u2)*v[i+1]+(u3-u2)*h*m(i+1)}
  if(Array.isArray(f))return f.map((_,q)=>ev(v.map(x=>x[q]),i,h,u));if(f&&typeof f==='object'){const o={};for(const q in f)o[q]=ev(v.map(x=>x[q]),i,h,u);return o}return f};
  return p=>{let i=0;while(i<n-2&&p>T[i+1])i++;const h=T[i+1]-T[i];return ev(ks.map(k=>k[1]),i,h,Math.min(1,Math.max(0,(p-T[i])/h)))}};
const C=Math.cos,both=(f)=>({L:f(1),R:f(-1)}),A2=(o,k)=>({[k+'L']:o.L,[k+'R']:o.R});
const arms=f=>A2(both(f),'arm'),legs=f=>A2(both(f),'leg'),feet=f=>A2(both(f),'foot');
const joint=(y,z,r,x=0)=>[x,y+.053*sin(r*R),z-.053*C(r*R)]; // cadera a partir de la articulación del muslo
const hDown=x=>({at:[.25*x,.80,.08],pole:[.4*x,0,-1],fing:[0,-1,.1],palm:[-x,0,0],curl:20});
const hUp=(x,y=1.98)=>({at:[.22*x,y,.05],pole:[x,0,.3],fing:[0,1,0],palm:[-.5*x,0,1],curl:8});
const hFloor=(x,z,w=.24)=>({at:[w*x,.062,z],pole:[.6*x,.2,-1],fing:[.1*x,-.1,1],palm:[0,-1,-.1],curl:-6});
const hBeside=(x,z)=>({at:[.27*x,.05,z],pole:[x,.3,0],fing:[.1*x,0,1],palm:[0,-1,0],curl:0});
const hChest=x=>({ch:[.034*x,.13,.27],at:[0,0,0],e:1,pole:[x,-.75,-.15],fing:[0,1,.22],palm:[-x,0,0],loc:1,curl:0});
const hHip=x=>({hipAt:[.205,.085,0],pole:[1,.15,-.35]}),hHead=x=>({head:[.115,.075,-.055],pole:[1,0,-.1]});
const reachD=(d,p=[0,0,-1])=>({free:1,at:[0,0,0],dir:d,pole:p});
const F=(x,z=.12,yaw=8,pitch=0,y=0)=>({at:[x,y,z],yaw:yaw*Math.sign(x||1),pitch});
const ang=a=>[0,sin(a*R),C(a*R)]; // dirección hacia los pies, a grados del piso
const LEG=(w,k,pt=35)=>({w,k:k||w,pt});
const run=(o)=>(p,J)=>{const c=sin(2*PI*p),l=Math.max(0,c)**1.6,r=Math.max(0,-c)**1.6,up=o.up*Math.abs(c),f=(x,e)=>({at:[.09*x,o.h*e,.12+o.f*e],yaw:4*x,pitch:o.tip*Math.abs(c)+8*e+16*sin(PI*Math.min(1,e))});
  return {hip:[0,J.hipY-.02+up,0],hipR:[2,0,0],spine:[3,o.tw*c,0],neck:[-3,-o.tw*c,0],armL:arm(10,o.a0-o.a*c,o.b),armR:arm(10,o.a0+o.a*c,o.b),footL:f(1,l),footR:f(-1,r)}};
const quad=()=>({fit:false,hip:joint(.487,-.22,80),hipR:[80,0,0],spine:[0,0,0],neck:[-22,0,0],...arms(x=>hFloor(x,.26,.2)),...legs(x=>LEG([.03*x,-1,0],[0,-.03,-1],62))});
const supine=(o={})=>({fit:false,hip:[0,.105,0],hipR:[-90,0,0],spine:[2,0,0],neck:[4,0,0],...arms(x=>hBeside(x,.10)),...o});
const crouchJump=(t,o)=>{const g=ss(.42,1,t);return {hip:[0,mix(o.low,.93+o.up,t),mix(-.2,0,t)],hipR:[mix(o.lean,2,t),0,0],spine:[mix(6,0,t),0,0],neck:[mix(-20,-4,t),0,0],...feet(x=>({at:[mix(o.x0,o.x1,g)*x,o.up*g,.12],yaw:mix(12,o.yaw||8,t)*x,pitch:38*ss(.3,.75,t)})),knee:[mix(.35,.12,t),0,1]}};
const lungeT=q=>({e:ss(.02,.26,q)*(1-ss(.72,.97,q)),b:ss(.12,.44,q)*(1-ss(.54,.84,q))});
const kneeP=(t)=>{const h=mix(.555,.235,t),ph=Math.asin((h-.07)/.885)/R,r=90-ph,s=sin(ph*R),c=C(ph*R);return {fit:false,hip:joint(.07+.43*s,-.42+.43*c,r),hipR:[r,0,0],spine:[0,0,0],neck:[-20,0,0],...arms(x=>hFloor(x,.36,.27)),...legs(x=>LEG([.02*x,-s,-c],[0,.72,-.69],40))}};
const worm=(m,r)=>{const a=mix(82,17,m)*R,y=.17+.905*sin(a),z=-.60+.905*C(a),rr=r??Math.acos(Math.max(-.93,(.535-y)/.457))/R;return {y,z,r:rr,sz:z+.457*sin(rr*R)}};
Object.assign(MOVES,{
 // cardio
 march:{s:1.5,cyc:true,view:[48,8],pose:run({up:.012,h:.24,f:.24,tip:4,tw:5,a0:4,a:32,b:55})},
 climb:{s:.9,cyc:true,view:[64,12],pose(p){const c=C(2*PI*p),l=ss(-.75,.75,c),f=(x,e)=>{const m=sin(PI*e);return {at:[(.10-.02*e)*x,.13*e+.05*m,mix(-.78,.05,e)],yaw:0,pitch:mix(77,46,e)+6*m,pole:[.12*x,mix(-1,-.1,ss(0,.35,e)),mix(.1,1,ss(0,.35,e))]}},u=.012*(1-c*c);
   return {plank:.55+u,sag:-.035-u,z:-.78,neck:[-18,0,0],hipTw:0,spine:[3,0,0],...arms(x=>hFloor(x,.555)),footL:f(1,l),footR:f(-1,1-l)}}},
 burpee:{s:4.4,cyc:true,view:[60,8],follow:[.45,.0],pose:(()=>{
   const st={hip:[0,.97,0],hipR:[2,0,0],spine:[2,0,0],neck:[-3,0,0],knee:[.12,0,1],...arms(hDown),...feet(x=>F(.14*x))},
   dn={hip:[0,.66,-.17],hipR:[44,0,0],spine:[14,0,0],neck:[-22,0,0],knee:[.35,0,1],...arms(x=>({at:[.23*x,.40,.34],pole:[.5*x,.1,-1],fing:[0,-.7,.7],palm:[-.4*x,-.7,-.5],curl:4})),...feet(x=>F(.14*x,.12,10,10))},
   cr={hip:[0,.44,-.10],hipR:[66,0,0],spine:[14,0,0],neck:[-30,0,0],knee:[.45,0,1],...arms(x=>hFloor(x,.40)),...feet(x=>F(.14*x,.12,10,36))},
   h1={hip:[0,.60,-.08],hipR:[84,0,0],spine:[6,0,0],neck:[-34,0,0],knee:[.2,-.2,1],...arms(x=>hFloor(x,.40)),...feet(x=>F(.13*x,-.36,4,62,.10))},
   pl={hip:[0,.405,-.035],hipR:[74,0,0],spine:[0,0,0],neck:[-22,0,0],knee:[.1,-.6,.6],...arms(x=>hFloor(x,.40)),...feet(x=>F(.12*x,-.87,0,76))},
   pb={...pl,hip:[0,.385,-.03],hipR:[76,0,0],spine:[-4,0,0]},
   up={hip:[0,.70,-.14],hipR:[34,0,0],spine:[8,0,0],neck:[-18,0,0],knee:[.3,0,1],...arms(x=>({at:[.28*x,.62,.02],pole:[.5*x,.1,-1],fing:[0,-1,.1],palm:[-x,-.1,0],curl:15})),...feet(x=>F(.14*x,.12,10,6))},
   to={hip:[0,1.05,0],hipR:[3,0,0],spine:[-2,0,0],neck:[-6,0,0],knee:[.12,0,1],...arms(x=>({at:[.25*x,1.62,.38],pole:[x,-.3,-.2],fing:[0,.8,.6],palm:[-.4*x,-.5,.7],curl:10})),...feet(x=>F(.14*x,.12,10,42))},
   ap={hip:[0,1.30,0],hipR:[-2,0,0],spine:[-5,0,0],neck:[-8,0,0],knee:[.12,0,1],...arms(x=>hUp(x,2.24)),...feet(x=>F(.13*x,.09,10,46,.24))},
   ld={hip:[0,1.02,0],hipR:[4,0,0],spine:[2,0,0],neck:[-4,0,0],knee:[.12,0,1],...arms(x=>({at:[.27*x,1.60,.34],pole:[x,-.3,-.2],fing:[0,.7,.7],palm:[-.4*x,-.5,.7],curl:10})),...feet(x=>F(.14*x,.12,10,36))},
   ab={hip:[0,.82,-.09],hipR:[17,0,0],spine:[6,0,0],neck:[-12,0,0],knee:[.2,0,1],...arms(x=>({at:[.27*x,.86,.24],pole:[.5*x,-.2,-1],fing:[0,-.7,.5],palm:[-x,-.2,0],curl:15})),...feet(x=>F(.14*x,.12,10,2))};
   return curve([[0,st],[.10,dn],[.18,cr],[.215,cr],[.265,h1],[.325,pl],[.35,pb],[.42,pl],[.475,h1],[.53,cr],[.62,up],[.69,to],[.765,ap],[.84,ld],[.905,ab],[1,st]])})()},
 skater:{s:2.4,cyc:true,view:[12,8],pose:p=>alt(q=>{const a={hip:[.26,.70,-.04],hipR:[30,8,0],spine:[8,14,0],neck:[-24,-16,0],armL:arm(28,-48,25),armR:{abd:-4,fwd:48,bend:45},footL:F(.34,.12,8),footR:{at:[.10,.07,-.44],yaw:0,pitch:58}},b=ss(.22,.72,q),o=lerpP(a,mir(a),b),u=.13*sin(PI*b);
   o.hip[1]+=u*1.3+.08*sin(PI*b);o.footL.at[1]+=u;o.footR.at[1]+=u;o.footL.pitch+=20*sin(PI*b);o.footR.pitch+=8*sin(PI*b);return o})(p)},
 butt:{s:.8,cyc:true,view:[64,8],pose(p,J){const c=sin(2*PI*p),l=Math.max(0,c)**1.5,r=Math.max(0,-c)**1.5,f=(x,e)=>({at:[.09*x,0,.12],yaw:3*x,pitch:mix(12*Math.abs(c),118,e),an:[.09*x,.66,-.30],e});
   return {hip:[0,J.hipY-.02+.03*Math.abs(c),0],hipR:[4,0,0],spine:[4,6*c,0],neck:[-5,-6*c,0],armL:arm(10,6-38*c,85),armR:arm(10,6+38*c,85),footL:f(1,l),footR:f(-1,r)}}},
 starjump:{s:1.7,view:[0,8],pose:t=>({...crouchJump(t,{low:.56,up:.24,lean:36,x0:.15,x1:.50,yaw:22}),...arms(()=>arm(mix(16,132,t),mix(34,3,ss(0,.7,t)),mix(18,5,t)))})},
 boxing:{s:1.15,cyc:true,view:[42,8],pose(p){const c=sin(2*PI*p),l=Math.max(0,c)**1.5,r=Math.max(0,-c)**1.5,g=(x,e)=>({ch:[.10*x,.33,.25],at:[0,0,0],e:1,pole:[.45*x,-1,-.15],free:e,dir:[-.16*x,.06,1],fwd1:1,curl:88});
   return {hip:[0,.875,.06],hipR:[3,-8*c,0],spine:[5,-24*c,0],neck:[-5,30*c,0],armL:g(1,l),armR:g(-1,r),footL:F(.13,.36,4),footR:F(-.14,-.08,28,14)}}},
 jumprope:{s:.56,cyc:true,view:[20,8],pose(p,J){const u=.065*Math.max(0,sin(2*PI*p-.6)),w=2*PI*p;return {hip:[0,J.hipY-.025+u-.012*Math.max(0,-sin(2*PI*p-.6)),0],hipR:[2,0,0],spine:[2,0,0],neck:[-3,0,0],
   ...arms(x=>({at:[(.37+.025*C(w))*x,.99+.025*sin(w)+u*.6,.17],pole:[.25*x,-.3,-1],fing:[.8*x,-.15,.6],palm:[0,-.3,1],curl:70})),...feet(x=>F(.065*x,.12,4,14+u*160,u))}}},
 tuckjump:{s:1.9,cyc:true,view:[52,8],pose:(()=>{const c={hip:[0,.64,-.16],hipR:[32,0,0],spine:[6,0,0],neck:[-20,0,0],...arms(x=>({at:[.27*x,.72,-.02],pole:[.5*x,.2,-1],fing:[0,-1,.2],palm:[-x,0,0],curl:15})),...feet(x=>F(.12*x))},
   e={hip:[0,.99,0],hipR:[4,0,0],spine:[0,0,0],neck:[-4,0,0],...arms(x=>({at:[.22*x,1.20,.40],pole:[.7*x,-.5,-.6],fing:[0,.2,1],palm:[-.6*x,-1,0],curl:15})),...feet(x=>F(.12*x,.12,8,40))},
   a={hip:[0,1.17,0],hipR:[6,0,0],spine:[18,0,0],neck:[-14,0,0],...arms(x=>({at:[.20*x,1.17,.42],pole:[.7*x,-.5,-.6],fing:[0,-.2,1],palm:[-.6*x,-1,0],curl:15})),...feet(x=>F(.12*x,.36,6,24,.68))};
   return keys([[0,c],[.05,c],[.24,e],[.5,a],[.76,e],[.95,c],[1,c]])})()},
 lathop:{s:1.2,view:[10,8],pose(t,J){const k=2*t-1,u=.15*sin(PI*t),d=.05*(1-sin(PI*t));return {hip:[.22*k,J.hipY-.05-d+u,-.03-d],hipR:[8+60*d,0,5*k],spine:[4,0,3*k],neck:[-8,0,-8*k],...arms(()=>arm(24,14,70)),...feet(x=>F(.24*k+.06*x,.12,2,10+22*sin(PI*t),u))}}},
 squatjump:{s:1.8,view:[52,8],pose:t=>({...crouchJump(t,{low:.52,up:.24,lean:36,x0:.17,x1:.13}),...arms(()=>arm(12,mix(80,-28,t),mix(30,8,t)))})},
 // piernas
 bridge:{s:2.6,view:[64,12],pose(t){const a=mix(0,33,t);return supine({hip:[0,mix(.105,.355,t),-.38+.457*C(a*R)],hipR:[-90-a,0,0],spine:[2+a*.2,0,0],neck:[4+a*.8,0,0],...arms(x=>hBeside(x,.0)),...feet(x=>F(.13*x,.62,4)),knee:[.05,1,.4]})}},
 sbridge:{s:2.6,view:[64,12],pose(t){const a=mix(0,33,t);return supine({hip:[0,mix(.105,.355,t),-.38+.457*C(a*R)],hipR:[-90-a,0,0],spine:[2+a*.2,0,0],neck:[4+a*.8,0,0],...arms(x=>hBeside(x,.0)),footR:F(-.13,.62,4),legL:LEG([.04,sin(mix(24,36,t)*R),C(mix(24,36,t)*R)],null,20),knee:[.05,1,.4]})}},
 calf:{s:2.2,view:[62,8],pose:(t,J)=>({hip:[0,J.hipY+.09,0],hipR:[1,0,0],spine:[1,0,0],neck:[-2,0,0],...arms(()=>arm(9,3,10)),...feet(x=>F(.10*x,.12,6,42*t))})},
 sumo:{s:2.6,view:[16,8],pose:t=>({hip:[0,mix(.86,.52,t),mix(0,-.09,t)],hipR:[mix(2,14,t),0,0],spine:[2,0,0],neck:[mix(-3,-12,t),0,0],...arms(hChest),...feet(x=>F(.43*x,.06,42)),knee:[1,0,.8]})},
 sq_hold:{s:4,view:[52,8],pose:(t,J)=>{const o=MOVES.squat.pose(1,J);o.hip[1]+=.012*t;return o}},
 sidelunge:{s:5,cyc:true,view:[10,8],pose:(p,J)=>alt(q=>{const {e,b}=lungeT(q);return {hip:[.40*b+.10*e*(1-b),mix(J.hipY-.012,.56,b),-.20*b],hipR:[mix(1,32,b),0,0],spine:[2,0,0],neck:[-18*b,0,0],...arms(hChest),footL:{at:[.10+.56*e,.09*sin(PI*e),.12],yaw:8+10*e,pitch:0},footR:F(-.10),knee:[.35,0,1]}})(p)},
 revlunge:{s:5,cyc:true,view:[62,8],pose:(p,J)=>alt(q=>{const {e,b}=lungeT(q);return {hip:[0,mix(J.hipY-.012,.52,b),-.24*b-.05*e*(1-b)],hipR:[mix(1,6,b),0,0],spine:[1,0,0],neck:[-3,0,0],...arms(hHip),footL:F(.10,.12,4),footR:{at:[-.10,.08*sin(PI*e),.12-.66*e],yaw:-4,pitch:56*ss(0,.8,e)}}})(p)},
 curtsy:{s:5,cyc:true,view:[14,8],pose:(p,J)=>alt(q=>{const {e,b}=lungeT(q);return {hip:[.07*b,mix(J.hipY-.012,.60,b),-.13*b],hipR:[mix(1,12,b),-10*b,0],spine:[2,8*b,0],neck:[-8*b,0,0],...arms(hChest),footL:F(.10,.12,8),footR:{at:[-.10+.46*e,.09*sin(PI*e),.12-.56*ss(0,.7,e)],yaw:-4-10*e,pitch:56*ss(0,.8,e)}}})(p)},
 glutekick:{s:2,view:[66,12],pose(t){const o=quad(),a=ss(.0,1,t);o.legL=LEG([.03,-C(97*a*R),-sin(97*a*R)],[0,sin(84*a*R)-.03,-C(84*a*R)],mix(62,8,a));o.neck=[-22,0,0];o.spine=[-4*a,0,0];return o}},
 sideleg:{s:2.2,view:[6,8],pose(t,J){const a=mix(5,46,t)*R;return {hip:[-.07,J.hipY-.012,0],hipR:[1,0,4*t],spine:[1,0,2*t],neck:[-2,0,-4*t],...arms(hHip),footR:F(-.10,.12,4),legL:LEG([sin(a),-C(a),.04],[sin(a),-C(a),-.02],4)}}},
 bulgarian:{s:2.8,view:[62,8],prop:'bench',propZ:-.84,pose:t=>({hip:[0,mix(.88,.60,t),mix(-.04,-.10,t)],hipR:[mix(5,14,t),0,0],spine:[2,0,0],neck:[-8,0,0],...arms(hHip),footR:F(-.10,.36,4),footL:{at:[.10,.4,-.7],yaw:0,pitch:158,an:[.10,.52,-.68],e:1}})},
 sldl:{s:3.2,view:[66,8],pose(t,J){const r=mix(2,76,t),a=mix(4,80,t)*R;return {hip:[-.05,J.hipY-.02,-.07*t],hipR:[r,0,0],spine:[0,0,0],neck:[-28*t,0,0],...arms(x=>({...reachD([.06*x,-1,mix(.08,.0,t)],[.3*x,.1,-1])})),footR:F(-.09,.12,3),legL:LEG([.02,-C(a),-sin(a)],null,mix(8,20,t)),knee:[.12,0,1]}}},
 // brazos
 kneepush:{s:2.2,view:[62,14],pose:kneeP},
 inclinepush:{s:2.2,view:[62,10],prop:'bench',propZ:.42,pose:t=>({plank:mix(.985,.70,t),z:-.72,neck:[-12,0,0],...arms(x=>({at:[.27*x,.502,.33],pole:[.8*x,.1,-.8],fing:[.1*x,-.1,1],palm:[0,-1,-.1],curl:-4}))})},
 pike:{s:2.6,view:[66,10],pose(t){const r=mix(142,150,t),y=mix(.86,.80,t);return {hip:joint(y,mix(-.06,.0,t),r),hipR:[r,0,0],spine:[0,0,0],neck:[mix(-4,-34,t),0,0],...arms(x=>({...hFloor(x,.36,.26),pole:[.9*x,.2,-.5]})),...feet(x=>F(.11*x,-.60,0,36)),knee:[.05,0,1]}}},
 armcircles:{s:1.3,cyc:true,view:[24,8],pose(p,J){const w=2*PI*p;return {hip:[0,J.hipY-.012,0],hipR:[1,0,0],spine:[1,0,0],neck:[-2,0,0],...arms(()=>arm(88+9*sin(w),9*C(w),2)),...feet(x=>F(.13*x))}}},
 plankup:{s:4.8,cyc:true,view:[58,14],pose(p){const u=(a,b)=>ss(a,a+.18,p)*(1-ss(b,b+.18,p)),r=u(.02,.52),l=u(.22,.74),h=(x,e,m)=>({at:[mix(.17,.24,e)*x,mix(.05,.062,e)+.07*sin(PI*m),mix(.80,.555,e)],pole:[mix(.15,.6,e)*x,mix(-1,-.1,e),mix(-.25,-1,e)],fing:[mix(-.1,.1,e)*x,0,1],palm:[0,-1,0],curl:-4}),k=(l+r)/2;
   return {plank:.315+.232*k,roll:-7*(r-l),z:-.78,neck:[-18,0,0],armL:h(1,l,l),armR:h(-1,r,r)}}},
 shouldertap:{s:2.6,cyc:true,view:[40,16],pose:p=>alt(q=>{const e=ss(.05,.38,q)*(1-ss(.6,.93,q));return {plank:.547,z:-.78,sx:-.05*e,neck:[-18,0,0],armR:hFloor(-1,.555,.22),armL:{...hFloor(1,.555,.22),ch:[-.075,.215,.235],e,pole:[mix(.6,1,e),mix(.2,-.5,e),mix(-1,-.55,e)],fing2:[-1,.12,-.28],palm2:[-.25,0,-1],curl:mix(-6,12,e)}}})(p)},
 inchworm:{s:8,cyc:true,view:[64,10],follow:[.45,.55],pose:p=>{const h=ss(0,.17,p)*(1-ss(.84,1,p)),m=ss(.17,.45,p)*(1-ss(.55,.83,p)),w=worm(m),st=worm(0,2),a=mix(90,82,h),y=mix(.95,w.y,h),z=mix(-.655,w.z,h),r=mix(2,w.r,h),
   step=x=>{const n=3,f=m*n+(x>0?.5:0),i=Math.floor(f),g=ss(.2,.8,f-i),k=(m<=0||m>=1)?m:Math.min(1,Math.max(0,(i+g-(x>0?.5:0))/n)),lift=(m>0&&m<1)?.05*sin(PI*ss(.2,.8,f-i)):0;return [k,lift]};
   return {hip:joint(y,z,r),hipR:[r,0,0],spine:[mix(2,h*(1-m)*14,h),0,0],neck:[mix(-2,-16*m,h),0,0],...arms(x=>{const [k,l]=step(x),zz=mix(worm(0).sz+.05,worm(1).sz,k),f=hFloor(x,zz),d=hDown(x);d.at[2]-=.62;f.at[1]+=l;return lerpP(d,f,h)}),...feet(x=>F(.10*x,-.55,2,mix(0,76,ss(.25,1,m)))),knee:[.05,0,1]}}},
 // abdomen
 bike:{s:2.6,cyc:true,view:[66,14],pose(p){const c=sin(2*PI*p),l=.5+.5*c,r=.5-.5*c,g=(x,e)=>LEG([.05*x,mix(.30,.96,e),mix(.95,-.12,e)],[0,mix(.22,-.10,e),1],30);return supine({spine:[36,34*c,0],neck:[10,0,0],...arms(hHead),legL:g(1,l),legR:g(-1,r)})}},
 legs:{s:3,view:[68,12],pose:t=>supine({...legs(x=>LEG([.03*x,sin(mix(7,86,t)*R),C(mix(7,86,t)*R)],null,30))})},
 russian:{s:2,view:[38,10],pose(t){const k=2*t-1;return {fit:false,hip:[0,.115,0],hipR:[-42,0,0],spine:[16,40*k,0],neck:[8,-14*k,0],...arms(x=>({ch:[.034*x,.06,.34],at:[0,0,0],e:1,pole:[x,-.6,-.1],loc:1,fing:[0,.15,1],palm:[-x,0,0],curl:0})),...legs(x=>LEG([.06*x,.62,.78],[-.02*x,-.18,.98],12))}}},
 flutter:{s:.8,view:[68,12],pose:t=>supine({spine:[14,0,0],neck:[12,0,0],legL:LEG([.04,...ang(mix(6,28,t)).slice(1)],null,40),legR:LEG([-.04,...ang(mix(28,6,t)).slice(1)],null,40)})},
 deadbug:{s:5,cyc:true,view:[66,14],pose:p=>alt(q=>{const e=ss(.05,.42,q)*(1-ss(.58,.95,q)),a=mix(90,172,e)*R;return supine({armL:reachD([.06,sin(a),C(a)],[1,0,0]),armR:reachD([-.06,1,0],[-1,0,0]),legL:LEG([.04,1,.05],[0,.02,1],10),legR:LEG([-.04,mix(1,.16,e),mix(.05,1,e)],[0,mix(.02,.16,e),1],mix(10,25,e))})})(p)},
 vup:{s:2.6,view:[68,10],pose(t){const a=mix(176,34,t)*R;return supine({hipR:[mix(-90,-52,t),0,0],spine:[mix(0,34,t),0,0],neck:[mix(4,6,t),0,0],...arms(x=>reachD([.07*x,sin(a),C(a)],[x,.2,0])),...legs(x=>LEG([.03*x,...ang(mix(4,52,t)).slice(1)],null,38))})}},
 sideplankdip:{s:2.4,view:[66,10],pose(t){const o=MOVES.side.pose(0);o.plank=.515;o.sag=mix(-.03,.17,t);o.spine=[0,0,mix(4,-27,t)];o.neck=[0,0,mix(-2,14,t)];return o}},
 hollow:{s:3.4,view:[68,10],pose:t=>supine({spine:[mix(30,34,t),0,0],neck:[10,0,0],...arms(x=>reachD([.12*x,.50,-.84],[x,0,0])),...legs(x=>LEG([.03*x,...ang(mix(20,24,t)).slice(1)],null,40))})},
 revcrunch:{s:2.4,view:[66,12],pose:t=>supine({hip:[0,mix(.105,.225,t),mix(0,-.06,t)],hipR:[mix(-90,-128,t),0,0],spine:[mix(2,38,t),0,0],...arms(x=>hBeside(x,.06)),...legs(x=>LEG([.05*x,mix(.92,.52,t),mix(.38,-.85,t)],[0,mix(-.30,.42,t),mix(.95,.9,t)],25))})},
 superman:{s:2.6,view:[66,12],pose:t=>({fit:false,hip:[0,.115,0],hipR:[90,0,0],spine:[mix(-5,-32,t),0,0],neck:[mix(-48,-20,t),0,0],...arms(x=>({...reachD([.12*x,mix(-.07,.16,t),1],[x,.2,0]),fing:[.1*x,mix(0,.1,t),1],palm:[0,-1,.05]})),...legs(x=>LEG([.06*x,mix(-.03,.24,t),-1],null,62))})},
 birddog:{s:5,cyc:true,view:[64,12],pose:p=>alt(q=>{const e=ss(.05,.40,q)*(1-ss(.6,.95,q)),o=quad(),a=e*96*R,b=mix(-90,3,e)*R;o.legR=LEG([-.03,-C(a),-sin(a)],[0,mix(-.03,.10,e),-1],mix(62,25,e));
   o.armL={...o.armL,free:ss(0,.35,e),dir:[.04,sin(b),C(b)],keep:1,fing:[.05,mix(-.1,.04,e),1],palm:[-.5*e,-1,-.1]};o.neck=[-24,0,0];return o})(p)},
 // estiramiento
 reach:{s:7,cyc:true,view:[4,8],pose(p,J){const k=sin(2*PI*p);return {hip:[-.05*k,J.hipY-.02,0],hipR:[1,0,-6*k],spine:[1,0,-25*k],neck:[-2,0,4*k],...arms(x=>arm(162,2,10)),...feet(x=>F(.17*x))}}},
 toetouch:{s:6.5,view:[66,8],pose(t,J){return {hip:[0,J.hipY-.012,-.13*t],hipR:[mix(1,92,t),0,0],spine:[mix(1,40,t),0,0],neck:[mix(-2,14,t),0,0],...arms(x=>({at:[mix(.25,.13,t)*x,mix(.80,.13,t),mix(.08,.20,t)+.12*sin(PI*t)],pole:[.5*x,.1,-1],fing:[0,-1,mix(.1,.25,t)],palm:[-x*(1-t),0,-t],curl:10})),...feet(x=>F(.09*x,.12,3)),knee:[.05,0,1]}}},
 quad:{s:4.5,view:[62,8],pose:(t,J)=>({hip:[-.04,J.hipY-.012,0],hipR:[2,0,0],spine:[1,0,0],neck:[-3,0,0],armR:arm(78,14,6),armL:{at:[.15,.80+.02*t,-.27],pole:[.6,.2,-1],fing:[-.3,-.5,.6],palm:[-.1,-.7,.6],curl:55},footR:F(-.09,.12,3),footL:{at:[.1,0,0],yaw:0,pitch:150,an:[.12,.80+.02*t,-.235],e:1},knee:[.03,0,1]})},
 hamstring:{s:6.5,view:[66,10],pose:t=>({fit:false,hip:[0,.115,-.4],hipR:[mix(-8,30,t),0,0],spine:[mix(6,46,t),0,0],neck:[mix(0,8,t),0,0],...arms(x=>({at:[.13*x,mix(.24,.20,t),mix(.0,.46,t)],pole:[x,.5,-.2],fing:[0,-.1,1],palm:[0,-1,0],curl:8})),...legs(x=>({...LEG([.05*x,-.035,1],null,2),p:[0,1,0]}))})},
 catcow:{s:5,view:[68,10],pose(t){const o=quad(),r=mix(97,58,t);o.hip=joint(.487,-.22,r);o.hipR=[r,0,0];o.spine=[mix(-30,50,t),0,0];o.neck=[mix(-34,34,t),0,0];return o}},
 cobra:{s:5.5,view:[64,10],pose:t=>({fit:false,hip:[0,mix(.125,.15,t),-.25],hipR:[mix(86,66,t),0,0],spine:[mix(-26,-58,t),0,0],neck:[mix(-14,-10,t),0,0],...arms(x=>({...hFloor(x,.17,.25),pole:[.45*x,.1,-1]})),...legs(x=>LEG([.05*x,mix(-.05,-.10,t),-1],[.02*x,-.02,-1],66))})},
 childpose:{s:5,view:[74,14],pose:t=>({fit:false,hip:joint(.255-.006*t,-.42,80),hipR:[80,0,0],spine:[21+2*t,0,0],neck:[-26,0,0],...arms(x=>({at:[.20*x,.05,.56+.015*t],pole:[x,.35,0],fing:[-.05*x,-.02,1],palm:[0,-1,0],curl:-4})),...legs(x=>LEG([.17*x,-.40,.90],[-.09*x,-.05,-1],70))})}
});

// ---- gestos de los coaches (nunca hacen ejercicios)
const cl=(ch,pole,fing,palm,curl)=>({ch,at:[0,0,0],e:1,loc:1,pole,fing,palm,curl}),atBack=x=>cl([.065*x,-.155,-.135],[x,.1,-.55],[-.8*x,-.5,0],[0,.1,-1],35),onHip=x=>cl([.215*x,-.125,.035],[x,.15,-.35],[-.12*x,-.55,.8],[-x,-.15,-.15],25),std=o=>({hip:[0,.99,0],hipR:[0,0,0],spine:[0,0,0],neck:[0,0,0],...feet(x=>F(.15*x,.12,12)),...o});
const salR={ch:[-.205,.462,.150],at:[0,0,0],e:1,pole:[-1,-.35,.15],loc:1,fing:[.80,.52,.22],palm:[.25,-.75,.62],curl:-3},dnR={ch:[-.26,-.245,.06],at:[0,0,0],e:1,pole:[-.5,0,-1],loc:1,fing:[0,-1,.1],palm:[1,0,0],curl:18},dnL=mir({armR:dnR}).armL;
Object.assign(MOVES,{
 sargento_idle:{s:4,dist:4.75,y:.95,view:[14,4],pose:t=>std({spine:[-2-1.5*t,0,0],neck:[1,0,0],...arms(atBack)})},
 sargento_hola:{s:3.4,cyc:true,once:.5,dist:4.75,y:.95,view:[14,4],pose:p=>{const e=ss(.10,.24,p)*(1-ss(.74,.90,p));return std({...feet(x=>F(.07*x,.12,16)),spine:[-3-2*e,0,0],neck:[-1,0,0],armL:dnL,armR:mx(dnR,salR,e)})}},
 sargento_mitad:{s:1.5,cyc:true,dist:4.75,y:.95,view:[20,4],pose:p=>{const c=.5-.5*C(2*PI*p);return std({hip:[0,.945-.012*c,.03*c],hipR:[4+3*c,0,0],spine:[3+3*c,14,0],neck:[-4,-14,0],...feet(x=>F(.17*x,.12+(x<0?.10:0),14)),armL:onHip(1),armR:{ch:[-.25,mix(.22,.36,c),mix(.33,.38,c)],at:[0,0,0],e:1,pole:[-.5,-1,-.1],loc:1,fing:[.1,.75,.6],palm:[.9,-.2,.2],curl:mix(84,88,c)}})}},
 sargento_fin:{s:7,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>{const e=ss(.03,.11,p)*(1-ss(.80,.88,p)),n=ss(.40,.45,p)*(1-ss(.50,.56,p));return std({...feet(x=>F(.07*x,.12,16)),spine:[-3-2*e,0,0],neck:[-1+9*n,0,0],armL:dnL,armR:mx(dnR,salR,e)})}},
 sargento_medalla:{s:3.4,dist:4.75,y:.95,view:[12,4],prop:'medal',pose:t=>std({hipR:[3+3*t,0,0],spine:[2+3*t,0,0],neck:[-3+3*t,0,0],...arms(x=>({ch:[.085*x,.16,mix(.36,.43,t)],at:[0,0,0],e:1,pole:[.8*x,-1,-.2],loc:1,fing:[-.25*x,.10,1],palm:[-.55*x,.85,.1],curl:34}))})}
});
const side0=x=>cl([.285*x,-.235,.075],[.55*x,0,-1],[-.05*x,-1,.12],[-x,0,-.15],24),
 baoR=cl([-.100,.176,.306],[-1,-.42,.12],[.97,.03,.20],[.05,-.42,-.9],88),baoL=cl([.046,.112,.318],[1,-.42,.12],[-.36,.92,.06],[-.90,-.36,-.10],-2),bao=x=>x>0?baoL:baoR,belly=side0;
Object.assign(MOVES,{
 sensei_idle:{s:5,dist:4.75,y:.95,view:[14,4],pose:t=>std({spine:[1.5*t,0,0],neck:[2,0,0],...feet(x=>F(.12*x,.12,12)),...arms(side0)})},
 sensei_hola:{s:4.4,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>{const g=ss(.02,.20,p)*(1-ss(.80,.98,p)),b=ss(.30,.45,p)*(1-ss(.58,.74,p));return std({hip:[0,.99,-.05*b],hipR:[13*b,0,0],spine:[2+7*b,0,0],neck:[2+7*b,0,0],...feet(x=>F(.08*x,.12,10)),...arms(x=>mx(side0(x),bao(x),g))})}},
 sensei_mitad:{s:4.6,cyc:true,dist:4.75,y:.95,view:[26,5],pose:p=>{const c=.5-.5*C(2*PI*p),q=sin(2*PI*p);return std({hip:[0,.93-.05*c,.02+.05*c],hipR:[2+3*c,0,0],spine:[2,6*q,0],neck:[0,-6*q,0],knee:[.35,0,1],...feet(x=>F(.20*x,.12,16)),...arms(x=>cl([mix(.13,.12,c)*x,mix(-.02,.20,c)+.05*q,mix(.17,.40,c)],[x,-.7,-.35],[0,mix(.45,.95,c),mix(.85,.32,c)],[-.1*x,mix(-.75,-.25,c),mix(.45,.95,c)],6))})}},
 sensei_fin:{s:7,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>{const b=ss(.14,.30,p)*(1-ss(.55,.74,p));return std({hip:[0,.99,-.08*b],hipR:[17*b,0,0],spine:[12*b,0,0],neck:[3+8*b,0,0],...feet(x=>F(.07*x,.12,10)),...arms(bao)})}},
 sensei_medalla:{...MOVES.sargento_medalla,s:4.6,pose:t=>{const o=MOVES.sargento_medalla.pose(t);o.hipR=[4+10*t,0,0];o.spine=[3+6*t,0,0];o.neck=[2+3*t,0,0];return o}}
});
const pz=(x,ch,o={})=>({...cl([ch[0]*x,ch[1],ch[2]],[.7*x,-1,-.15],[.06*x,1,.05],[.12*x,-.05,1],20),pz:1,...o}),sd=x=>({...side0(x),pz:0});
const sway=(p,a=1)=>{const q=sin(2*PI*p);return {hip:[.035*q*a,.965,0],hipR:[0,0,-3*q*a],spine:[-1,5*q*a,5*q*a],neck:[1,-3*q*a,-5*q*a],...feet(x=>F(.15*x,.12,14)),knee:[.2,0,1]}};
Object.assign(MOVES,{
 hippy_idle:{s:4.6,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>std({...sway(p),...arms(sd)})},
 hippy_hola:{s:4.2,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const g=ss(.02,.18,p)*(1-ss(.82,.98,p)),w=sin(2*PI*p*2)*g;return std({...sway(p,.8),neck:[1,0,6*g],armL:sd(1),armR:mx(sd(-1),pz(-1,[.265+.02*w,.335,.215],{fing:[-.10*w,1,.05]}),g)})}},
 hippy_mitad:{s:2.6,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const q=sin(2*PI*p),u=sin(4*PI*p);return std({...sway(p,1.7),armL:{...cl([.24+.09*q,.44+.05*u,.18],[1,-.6,-.1],[.35*q,1,.1],[.1,0,1],8),pz:0},armR:{...cl([-.24+.09*q,.44-.05*u,.18],[-1,-.6,-.1],[.35*q,1,.1],[-.1,0,1],8),pz:0}})}},
 hippy_fin:{s:4,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const q=sin(2*PI*p);return std({...sway(p,1.3),armL:pz(1,[.27,.33+.05*q,.22]),armR:pz(-1,[.27,.33-.05*q,.22])})}},
 hippy_medalla:{...MOVES.sargento_medalla,s:4,pose:t=>{const o=MOVES.sargento_medalla.pose(t);o.hipR=[3+2*t,0,3*t-1.5];o.spine=[3,3*t-1.5,2*t-1];o.neck=[0,0,5*t-2];return o}}
});
// Luna: porrista con pompones
const fistHip=x=>cl([.315*x,-.150,.055],[x,.05,-.45],[-.75*x,-.45,.45],[-.45*x,-.5,-.70],72);
const pom=(x,ch,f=[0,1,.1],po=[.8,-.5,-.35])=>cl([ch[0]*x,ch[1],ch[2]],[po[0]*x,po[1],po[2]],[f[0]*x,f[1],f[2]],[.1*x,-.1,1],72);
const vUp=(x,k=0)=>pom(x,[.425+.03*k,.635-.015*k,.08],[.5,1,.02]),vDn=(x,k=0)=>pom(x,[.50+.02*k,-.10,.10],[.75,-.8,.08],[.6,-.3,-.7]),chestP=x=>pom(x,[.155,.16,.30],[-.35,.75,.45],[.9,-.6,-.1]);
const boing=(p,a=.03,n=1)=>{const c=.5-.5*C(2*PI*p*n);return {hip:[0,.985-a*c,-.01*c],knee:[.22,0,1],...feet(x=>F(.12*x,.12,12))}};
Object.assign(MOVES,{
 luna_idle:{s:3.6,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>{const q=sin(2*PI*p);return std({...boing(p,.018,2),hipR:[0,4*q,-2.5*q],spine:[-2,-3*q,3.5*q],neck:[1,2*q,5*q],...arms(fistHip)})}},
 luna_hola:{s:3.6,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const g=ss(.02,.15,p)*(1-ss(.84,.98,p)),w=sin(2*PI*p*5)*g;return std({...boing(p,.028,3),hipR:[0,0,-2.5*g],spine:[-2,0,4*g],neck:[-1,0,-7*g],armL:fistHip(1),armR:mx(fistHip(-1),pom(-1,[.36+.05*w,.64,.10],[.25+.35*w,1,.1]),g)})}},
 luna_mitad:{s:2.4,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const q=p*4%1,i=Math.floor(p*4)%4,e=ss(0,.34,q),K=[chestP,vUp,chestP,vDn],a=K[(i+3)%4],b=K[i],h=.5-.5*C(2*PI*p*2);return std({...boing(p,.05,4),hipR:[0,0,0],spine:[-2,0,3*sin(2*PI*p)],neck:[0,0,-5*sin(2*PI*p)],...arms(x=>mx(a(x),b(x),e))})}},
 luna_fin:{s:2.6,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{ // toma impulso, salta con los brazos en V y festeja
   const d=ss(.0,.13,p)*(1-ss(.16,.24,p)),t=Math.min(1,Math.max(0,(p-.21)/.23)),u=.15*4*t*(1-t),l=ss(.44,.50,p)*(1-ss(.52,.64,p)),a=ss(.13,.25,p)*(1-ss(.90,1,p)),k=sin(2*PI*p*9)*ss(.52,.62,p)*(1-ss(.86,.94,p)),op=ss(0,.45,t)*(1-ss(.55,1,t));
   return std({hip:[0,.985-.14*d-.09*l+u,-.05*d-.03*l],hipR:[12*d+6*l,0,0],spine:[8*d+3*l-3*a,0,2*k],neck:[-10*d-4*l-2*a,0,-3*k],knee:[.25+.2*op,0,1],...feet(x=>({at:[(.12+.13*op)*x,u*1.02,.12-.07*op],yaw:12*x,pitch:46*ss(0,.25,t)*(1-ss(.72,1,t))})),...arms(x=>mx(chestP(x),vUp(x,k*x),a))})}},
 luna_medalla:{...MOVES.sargento_medalla,nopom:1,s:3,pose:t=>{const o=MOVES.sargento_medalla.pose(t);o.hipR=[3+2*t,0,-3*t+1.5];o.spine=[2,-3*t+1.5,-2*t+1];o.neck=[0,0,8*t-3];return o}}
});
// Sentados o con apoyo: para personas mayores o para volver de a poco
const SIT=[0,.535,-.37],onSeat=x=>({at:[.285*x,.485,-.33],pole:[.7*x,0,-1],fing:[.05*x,-.55,.85],palm:[-.6*x,-.75,-.2],curl:20});
const hBack={at:[.44,1.035,.05],pole:[.6,-.5,-1],fing:[.35,-.42,.55],palm:[.35,-.9,-.1],curl:38}; // mano sobre el respaldo
const seated=o=>({fit:false,hip:SIT,hipR:[0,0,0],spine:[2,0,0],neck:[-2,0,0],...arms(onSeat),...feet(x=>F(.115*x,.085,6)),...o});
const besideC=(J,o)=>({hip:[0,J.hipY-.012,0],hipR:[1,0,0],spine:[1,0,0],neck:[-2,0,0],armL:hBack,armR:hHip(-1),...feet(x=>F(.09*x,.12,6)),...o});
Object.assign(MOVES,{
 sitstand:{s:2.6,view:[58,8],dist:5.3,y:.86,z:-.1,prop:'chair',pose(t){const b=ss(.22,1,t),l=36*ss(0,.42,t)*(1-ss(.48,1,t));return {hip:[0,mix(SIT[1],.985,b),mix(SIT[2],-.01,b)],hipR:[l,0,0],spine:[2+l*.25,0,0],neck:[-2-l*.55,0,0],...arms(()=>arm(6,mix(66,24,b),14)),...feet(x=>F(.115*x,.085,8))}}},
 seatmarch:{s:2.4,cyc:true,view:[52,10],dist:4.7,y:.70,z:-.1,prop:'chair',pose(p){const c=sin(2*PI*p),f=x=>{const e=Math.max(0,x*c)**1.3;return {at:[.115*x,.19*e,.085-.03*e],yaw:6*x,pitch:14*e}};return seated({footL:f(1),footR:f(-1)})}},
 kneeext:{s:5.6,cyc:true,view:[60,10],dist:4.9,y:.70,z:.05,prop:'chair',pose:p=>alt(q=>{const g=(e,x)=>{const a=mix(113,4,e)*R;return LEG([x*mix(.118,.03,e),-.042+.017*e,1],[x*mix(-.074,.01,e),-sin(a),C(a)],mix(-23,-6,e))},e=ss(.05,.42,q)*(1-ss(.58,.96,q));return seated({spine:[2-2*e,0,0],footL:undefined,footR:undefined,legL:g(e,1),legR:g(0,-1)})})(p)},
 seatarms:{s:2.8,view:[22,8],dist:5.2,y:.86,z:-.1,prop:'chair',pose:t=>seated({neck:[-2-5*t,0,0],...arms(()=>arm(mix(26,166,t),mix(8,3,t),mix(18,8,t)))})},
 wallpush:{s:2.6,view:[112,8],dist:5.1,y:.90,z:.15,prop:'wallf',pose(t){const a=mix(8.5,15.5,t);return {hip:[0,.09+.895*C(a*R),-.10+.895*sin(a*R)],hipR:[a,0,0],spine:[0,0,0],neck:[-3,0,0],...arms(x=>({at:[.245*x,1.275,.555],pole:[.85*x,-.75,-.55],fing:[.04*x,1,.12],palm:[0,.05,1],curl:-5})),...feet(x=>F(.10*x,.02,6,mix(0,7,t)))}}},
 chairleg:{s:2.6,view:[-10,8],dist:5.2,y:.93,prop:'chairl',pose(t,J){const a=mix(4,34,t)*R;return besideC(J,{hip:[.045,J.hipY-.012,0],hipR:[1,0,-2*t],neck:[-2,0,2*t],footL:F(.085,.12,4),footR:undefined,legR:LEG([-sin(a),-C(a),.03],[-sin(a),-C(a),-.02],4)})}},
 chaircalf:{s:2.4,view:[-52,8],dist:5.2,y:.93,prop:'chairl',pose:(t,J)=>besideC(J,{hip:[0,mix(J.hipY-.012,J.hipY+.078,t),0],armL:{...hBack,at:[.44,1.035,.05]},...feet(x=>F(.09*x,.12,6,38*t))})},
 onefoot:{s:3.6,view:[-46,8],dist:5.2,y:.93,prop:'chairl',pose(t,J){const w=.012*(t-.5);return besideC(J,{hip:[.05+w,J.hipY-.014,0],spine:[1,0,-1.5*(t-.5)],footL:F(.075,.12,4),footR:undefined,legR:LEG([-.04,-.30,.95],[0,-1,-.16+.06*t],12)})}},
 tandem:{s:3.6,view:[-50,10],dist:5.2,y:.93,prop:'chairl',pose(t,J){const w=.014*(t-.5);return besideC(J,{hip:[w,J.hipY-.035,.09],spine:[1,0,-2*(t-.5)],armL:{...hBack,at:[.44,1.035,.09]},footL:F(.012,.255,2),footR:F(-.012,-.035,2)})}}
});
// Capitán Poder: superhéroe con capa
const hFist=x=>cl([.262*x,-.135,.050],[x,.12,-.42],[-.80*x,-.42,.42],[-.35*x,-.45,-.80],86);
const fUp=(x,k=0)=>cl([.225*x,.690+k,.05],[x,-.1,-.25],[.02*x,1,.04],[-.25*x,.05,1],88),flex=(x,k=0)=>cl([(.335-.03*k)*x,.425+.02*k,.07],[x,-.42,-.12],[-.42*x,1,.05],[-1*x,-.25,-.15],88),punch=x=>cl([.11*x,.235,.455],[x,-.5,-.1],[-.05*x,.02,1],[-.2*x,-1,0],88);
const sideP=x=>cl([.60*x,.27,.17],[-.15*x,-1,-1],[1*x,.15,.1],[0,-1,.15],88); // el brazo sube y baja abriéndose al costado: el codo nunca se da vuelta
const via=(a,m,b,t)=>lerpP(lerpP(a,m,t),lerpP(m,b,t),t);
const firm=o=>std({hip:[0,.968,0],spine:[-4,0,0],neck:[1,0,0],knee:[.25,0,1],...feet(x=>F(.17*x,.12,16)),...o});
Object.assign(MOVES,{
 heroe_idle:{s:4.4,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>{const q=sin(2*PI*p);return firm({spine:[-4-1.2*q,0,0],neck:[1,7*sin(2*PI*p),0],...arms(hFist)})}},
 heroe_hola:{s:4.8,cyc:true,dist:4.75,y:.95,view:[12,3],pose:p=>{ // baja volando, aterriza y se planta
   const f=1-ss(.0,.40,p),l=ss(.30,.45,p)*(1-ss(.46,.68,p)),h=ss(.48,.84,p);
   return firm({hip:[0,.968+.34*f-.14*l,-.04*l],hipR:[6*f+11*l,0,0],spine:[-4+9*l,0,0],neck:[4*f-13*l+1,0,0],knee:[.25+.05*l,0,1],
     ...feet(x=>({at:[(.17-.06*f)*x,(x<0?.42:.36)*f,.12-(x<0?.08:.02)*f],yaw:16*x,pitch:(x<0?48:38)*ss(.05,.75,f)})),
     armL:lerpP(cl([.36,-.02,.10],[1,.1,-.4],[.35,-1,.2],[-.6,0,-.6],80),hFist(1),h),armR:via(fUp(-1),sideP(-1),hFist(-1),h)})}},
 heroe_mitad:{s:3.4,cyc:true,dist:4.75,y:.95,view:[12,3],pose:p=>{const a=ss(.0,.15,p)*(1-ss(.21,.38,p)),b=ss(.27,.44,p)*(1-ss(.50,.67,p)),k=sin(2*PI*p*3)*(1-a)*(1-b)*ss(0,.1,Math.min(p,1-p)+.02),m=x=>x<0?a:b;return firm({hip:[0,.955,.02],hipR:[2,6*(a-b),0],spine:[-3,13*(a-b),0],neck:[1,-17*(a-b),0],knee:[.3,0,1],...feet(x=>F(.20*x,.12,18)),...arms(x=>lerpP(flex(x,k),punch(x),m(x)))})}},
 heroe_fin:{s:5,cyc:true,dist:4.75,y:.95,view:[14,2],pose:p=>{ // se eleva con el puño al cielo
   const u=ss(.09,.34,p)*(1-ss(.68,.88,p)),d=ss(0,.09,p)*(1-ss(.09,.22,p))+ss(.80,.90,p)*(1-ss(.90,1,p)),g=ss(.03,.27,p)*(1-ss(.72,.98,p)),b=.02*sin(2*PI*(p-.34)*3)*u,y=.20*u+b;
   return firm({hip:[0,.968+y-.06*d,0],hipR:[3*u+5*d,0,0],spine:[-5,0,-2*g],neck:[-7*g+1,0,3*g],knee:[.25,0,1],footL:{at:[.17-.06*u,y,.12],yaw:16,pitch:42*u},footR:{at:[-(.17-.06*u),y+.15*u,.12-.03*u],yaw:-16+4*u,pitch:50*u},armL:hFist(1),armR:via(hFist(-1),sideP(-1),fUp(-1),g)})}},
 heroe_medalla:{...MOVES.sargento_medalla,s:4,pose:t=>{const o=MOVES.sargento_medalla.pose(t);o.spine=[-2+3*t,0,0];o.neck=[2+2*t,0,0];return o}}
});
// Coach energético: silbato, cronómetro, choque de manos y aplauso
const wSide=()=>cl([.292,-.225,.085],[.6,0,-1],[-.02,-1,.16],[-1,0,-.05],30),wLook=()=>cl([.115,.150,.315],[1,-.75,-.15],[-1,.30,.12],[.05,.30,-1],16),wHand=(l=0)=>mx(wSide(),wLook(),l),wShow=()=>cl([.275,.335,.270],[.8,-1,-.2],[-.12,1,.10],[-.10,.02,1],9),five=k=>cl([-.255,.395,.235+.17*k],[-1,-.8,-.25],[0,1,.06-.10*k],[.06,.05,1],-4),clap=(x,o)=>cl([(.036+.125*o)*x,.185+.02*o,.335],[x,-.75,-.25],[.10*o*x,.80,.60],[-x,0,-.05*o],-3);
const trot=(p,h=1)=>{const c=sin(2*PI*p),f=x=>{const e=Math.max(0,x*c)**2;return {at:[.115*x,.045*h*e,.12-.02*e],yaw:10*x,pitch:30*h*e}};return {hip:[.012*c,  .952+.014*h*C(4*PI*p),0],hipR:[1,0,-1.5*c],spine:[1,0,2.5*c],footL:f(1),footR:f(-1),knee:[.15,0,1]}};
Object.assign(MOVES,{
 coach1_idle:{s:4.4,cyc:true,dist:4.75,y:.95,view:[14,4],pose:p=>{const q=sin(2*PI*p),l=ss(.10,.22,p)*(1-ss(.50,.62,p));return std({hip:[.02*q,.968,0],hipR:[0,0,-2*q],spine:[-1,3*q,2.5*q],neck:[1+17*l,7*l-2*q,-2*q],knee:[.2,0,1],...feet(x=>F(.13*x,.12,13)),armL:wHand(l),armR:onHip(-1)})}},
 coach1_hola:{s:3.8,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const g=ss(.03,.20,p)*(1-ss(.72,.92,p)),k=ss(.30,.39,p)*(1-ss(.44,.60,p)),b=ss(.20,.29,p)*(1-ss(.29,.37,p));return std({hip:[0,.968-.012*b,.02*k],hipR:[3*k,6*k,0],spine:[-2*g+3*k,9*k-4*b,-3*g],neck:[-1,-10*k,5*g],knee:[.2,0,1],...feet(x=>F(.13*x,.12+(x<0?.04:0),13)),armL:wHand(),armR:mx(onHip(-1),five(k-.35*b),g)})}},
 coach1_mitad:{s:4.8,cyc:true,dist:4.75,y:.95,view:[12,4],pose:p=>{const g=ss(.04,.16,p)*(1-ss(.46,.58,p)),q=p*8%1,c=sin(2*PI*q);return std({...trot(q),neck:[0,8*g,0],armL:mx(cl([.20,.02+.06*c,.24-.03*c],[1,-.5,-.8],[-.25,.55,.85],[-1,-.1,.1],30),wShow(),g),armR:cl([-.20,.02-.06*c,.24+.03*c],[-1,-.5,-.8],[.15,.55,.85],[1,-.1,.1],80)})}},
 coach1_fin:{s:3.2,cyc:true,nopom:1,dist:4.75,y:.95,view:[12,4],pose:p=>{const q=p*8%1,o=.5-.5*C(2*PI*q),w=sin(2*PI*p);return std({hip:[.02*w,.962+.008*o,0],hipR:[1,0,-2*w],spine:[1,5*w,3*w],neck:[0,-4*w,4*w],knee:[.2,0,1],...feet(x=>F(.13*x,.12,13)),...arms(x=>clap(x,o))})}},
 coach1_medalla:{...MOVES.sargento_medalla,nopom:1,s:3.4,pose:t=>{const o=MOVES.sargento_medalla.pose(t);o.hipR=[3+2*t,0,2*t-1];o.spine=[2,2*t-1,1-2*t];o.neck=[1,0,6*t-3];return o}}
});
export const has=k=>!!MOVES[k];
export async function makeFigure(canvas,url,opt={}){
  const buf=await fetch(url).then(r=>{if(!r.ok)throw Error('no se pudo bajar el modelo');return r.arrayBuffer()});
  const hl=new DataView(buf).getUint32(0,true),head=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,hl))),o=4+hl;
  const J={};for(const k in head.joints)J[k]=V(...head.joints[k]);J.hipY=J.hips.y;
  const names=head.bones,ix=Object.fromEntries(names.map((n,i)=>[n,i]));
  const bones=names.map(()=>new Bone()),inv=names.map(n=>new Matrix4().makeTranslation(-J[n].x,-J[n].y,-J[n].z));
  const skel=new Skeleton(bones,inv),scene=new Scene(),man=new Group();bones.forEach(b=>man.add(b));scene.add(man);
  const poms=[],accs=[],uCut={value:0},uPat={value:0},uG={value:J.o0?J.o0.y:0},styles={},mats={},col={...COLORS,...head.colors,...opt.colors};
  for(const p of head.parts){
    const hst=p.name.startsWith('hair_')?p.name.slice(5):null;if(hst)p.name='hair';
    const g=new BufferGeometry();let m;const q=new Int16Array(buf,o+p.p,p.nv*3),f=new Float32Array(p.nv*3);for(let i=0;i<f.length;i++)f[i]=q[i]/16000;
    g.setAttribute('position',new BufferAttribute(f,3));
    g.setAttribute('skinIndex',new BufferAttribute(new Uint8Array(buf,o+p.i,p.nv*4),4));
    g.setAttribute('skinWeight',new BufferAttribute(new Uint8Array(buf,o+p.w,p.nv*4),4,true));
    g.setIndex(new BufferAttribute(new Uint16Array(buf.slice(o+p.t,o+p.t+p.nt*6)),1));g.computeVertexNormals();
    const eye=p.name.startsWith('eye');m=new MeshStandardMaterial({color:eye?0xffffff:col[p.name],roughness:eye?.25:p.name==='skin'?.62:.85,side:/shirt|shorts|pants|cuff|beret|band|belt|lapel|vest|acc_gorra|skirt|trim|capa|cuff/.test(p.name)?DoubleSide:0});
    const bias={shirt:.022,shorts:.012,sock:.008,shoe:.014,sole:.02,hair:.012,brow:.01}[p.name];const bs=head.bias&&(head.pat||p.name in head.bias)?head.bias[p.name]:bias,pat=head.pat&&head.pat[p.name];
    if(bs)m.onBeforeCompile=sh=>{ // la ropa siempre gana por milímetros a lo que tiene debajo
      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;').replace('#include <project_vertex>','#include <project_vertex>\nvRest=position;vec4 pb=projectionMatrix*vec4(mvPosition.xyz-normalize(mvPosition.xyz)*'+bs.toFixed(4)+',1.);gl_Position.z=pb.z/pb.w*gl_Position.w;');
      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;');
      if(pat==='camo')sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
float hsh(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float nz(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hsh(i),hsh(i+vec3(1,0,0)),f.x),mix(hsh(i+vec3(0,1,0)),hsh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hsh(i+vec3(0,0,1)),hsh(i+vec3(1,0,1)),f.x),mix(hsh(i+vec3(0,1,1)),hsh(i+vec3(1,1,1)),f.x),f.y),f.z);}`).replace('#include <color_fragment>',`#include <color_fragment>
vec3 cp=vRest*vec3(11.,15.,11.);float c1=nz(cp)*.7+nz(cp*2.3)*.3,c2=nz(cp*1.15+17.)*.7+nz(cp*2.6+5.)*.3,c3=nz(cp*1.3+41.)*.7+nz(cp*3.+9.)*.3;
diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.115,.135,.052),smoothstep(.53,.55,c1));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.155,.085,.042),smoothstep(.58,.60,c2));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.028,.032,.020),smoothstep(.645,.66,c3));`);
      if(pat==='tiedye')sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
vec3 td(float h){vec3 a=vec3(.86,.13,.10),b=vec3(.96,.62,.06),c=vec3(.10,.50,.34),d=vec3(.10,.24,.70),e=vec3(.46,.12,.56);h=fract(h)*5.;float f=smoothstep(.30,.70,fract(h));int i=int(floor(h));vec3 k[6];k[0]=a;k[1]=b;k[2]=c;k[3]=d;k[4]=e;k[5]=a;return mix(k[i],k[i+1],f);}`).replace('#include <color_fragment>',`#include <color_fragment>
{vec2 q=vec2(vRest.x,vRest.y-1.24);float r=length(q),an=atan(q.y,q.x);float w=.035*sin(an*9.+r*30.)+.02*sin(an*17.-r*60.);vec3 k=td(an/6.2832+r*3.1+w);float wh=smoothstep(.72,1.,sin((an+r*19.5)*5.+w*20.)*.5+.5)*.45;diffuseColor.rgb=mix(k,vec3(.93,.90,.82),wh);}`);
      if(pat==='denim')sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
{float n=sin(vRest.x*900.)*sin(vRest.y*900.)*.05;float wa=exp(-pow((vRest.y-.62)/.17,2.))*smoothstep(-.02,.09,vRest.z)*.30;diffuseColor.rgb=mix(diffuseColor.rgb*(1.+n),vec3(.42,.55,.72),wa);}`);
      if(pat==='heroe')sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
{float ax=abs(vRest.x),y=vRest.y;float e=y>.97?.118+.10*pow(max(0.,abs(y-1.13)),1.)*.5:mix(.196,.128,clamp((y-.10)/.87,0.,1.));float s=smoothstep(e-.0015,e+.0015,ax)*(1.-smoothstep(1.335,1.338,y+ (ax-.12)*.35))*(1.-step(.215,ax)*step(.75,y));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.010,.022,.115),s);}`);
      if(p.name==='hair'&&J.o0){sh.uniforms.uCut=uCut;sh.uniforms.uG=uG;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying float vTl;').replace('vRest=position;','vRest=position;vTl=skinIndex.x<.5&&skinWeight.x>.5?1.:0.;');sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform float uCut,uG;varying float vTl;').replace('void main() {',`void main() {
{float Y=(vRest.y-uG)*10.,Z=vRest.z*10.;if(uCut>.5&&uCut<1.5&&vTl<.5&&Y>8.32+clamp((Z+.9)/2.2,0.,1.1)*.46)discard;if(uCut>1.5&&vTl<.5&&Z>-1.12&&abs(Y-8.70-.05*Z)<.115)discard;}`)}
      if(p.name==='shirt'&&J.o0){sh.uniforms.uPat=uPat;sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
uniform float uPat;
float hsh(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float nz(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hsh(i),hsh(i+vec3(1,0,0)),f.x),mix(hsh(i+vec3(0,1,0)),hsh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hsh(i+vec3(0,0,1)),hsh(i+vec3(1,0,1)),f.x),mix(hsh(i+vec3(0,1,1)),hsh(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 td(float h){vec3 k[6];k[0]=vec3(.86,.13,.10);k[1]=vec3(.96,.62,.06);k[2]=vec3(.10,.50,.34);k[3]=vec3(.10,.24,.70);k[4]=vec3(.46,.12,.56);k[5]=k[0];h=fract(h)*5.;int i=int(floor(h));return mix(k[i],k[i+1],smoothstep(.3,.7,fract(h)));}
float sg(vec2 p,vec2 a,vec2 b){vec2 e=b-a,q=p-a;return length(q-e*clamp(dot(q,e)/dot(e,e),0.,1.));}`).replace('#include <color_fragment>',`#include <color_fragment>
{int P=int(uPat+.5);vec3 B=diffuseColor.rgb,A=dot(B,vec3(.33))>.62?vec3(.022,.034,.075):vec3(.93);vec3 v=vRest;float aa=.0012;
if(P==1){float f=abs(fract(v.y/.072)-.5);B=mix(B,A,smoothstep(.25-.02,.25+.02,f));}
else if(P==2){float d=abs(v.y-1.285);B=mix(B,A,1.-smoothstep(.034-aa,.034+aa,d));B=mix(B,A,(1.-smoothstep(.0075-aa,.0075+aa,abs(d-.052))));}
else if(P==3){if(v.z>.02){float d=min(sg(v.xy,vec2(-.045,1.345),vec2(.045,1.345)),sg(v.xy,vec2(.045,1.345),vec2(-.012,1.215)));B=mix(B,A,1.-smoothstep(.0135-aa,.0135+aa,d));}}
else if(P==4){B=mix(B,vec3(.022,.034,.075),smoothstep(-aa,aa,v.x+ (v.y-1.24)*.45));}
else if(P==5){vec2 q=vec2(v.x,v.y-1.26);float r=length(q),an=atan(q.y,q.x),w=.035*sin(an*9.+r*30.)+.02*sin(an*17.-r*60.);B=mix(td(an/6.2832+r*3.1+w),vec3(.93,.90,.82),smoothstep(.72,1.,sin((an+r*19.5)*5.+w*20.)*.5+.5)*.45);}
else if(P==6){vec3 c=v*vec3(11.,15.,11.);float a=nz(c)*.7+nz(c*2.3)*.3,b=nz(c*1.15+17.)*.7+nz(c*2.6+5.)*.3,d=nz(c*1.3+41.)*.7+nz(c*3.+9.)*.3;vec3 O=B;B=O*.62+.05;B=mix(B,O*.30+.015,smoothstep(.53,.55,a));B=mix(B,O*.9+.12,smoothstep(.58,.60,b));B=mix(B,O*.06+.008,smoothstep(.645,.66,d));}
else if(P==7){float n=nz(v*9.)*.6+nz(v*21.)*.4,m=nz(v*7.+30.);B=mix(vec3(.010,.012,.05),vec3(.16,.03,.26),smoothstep(.38,.72,n));B=mix(B,vec3(.03,.22,.42),smoothstep(.55,.8,m)*.8);vec3 g=v*62.,id=floor(g);float h=hsh(id);vec3 o=fract(g)-.5;B+=step(.93,h)*smoothstep(.34,.05,length(o))*vec3(1.,.95,.85)*(.5+h*.5);}
else if(P==8){float n=nz(v*vec3(30.,8.,30.));B=mix(vec3(.86,.50,.06),vec3(1.,.74,.20),n);}
diffuseColor.rgb=B;}`)}
      if(p.name==='hair')sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nfloat hs=sin(vRest.x*520.+sin(vRest.z*60.)*1.6)*.5+sin(vRest.x*230.+vRest.y*40.)*.5;diffuseColor.rgb*=1.1+.22*hs;');
    };m.customProgramCacheKey=()=>p.name+(pat||'')+(bs||0);
    if(eye){ // iris y pupila pintados por posición
      const c=new Float32Array(p.nv*3),mid=V(0,0,0);let zm=-9;for(let i=0;i<p.nv;i++){mid.x+=f[i*3]/p.nv;mid.y+=f[i*3+1]/p.nv;zm=Math.max(zm,f[i*3+2])}
      for(let i=0;i<p.nv;i++){const d=Math.hypot(f[i*3]-mid.x,f[i*3+1]-mid.y),front=f[i*3+2]>zm-.012;const v=front&&d<.0075?[.05,.03,.02]:[.95,.95,.95];c.set(v,i*3)}
      g.setAttribute('color',new BufferAttribute(c,3));m.vertexColors=true}
    if(hst==='rapado'){p.name='buzz';m.color.set(col.hair).lerp(m.color.clone().set(col.skin),.28)}else if(hst&&mats.hair)m=mats.hair;if(p.name==='lens'){m.transparent=true;m.opacity=.62;m.roughness=.15}mats[p.name]=m;const s=new SkinnedMesh(g,m);s.bind(skel,new Matrix4());s.frustumCulled=false;s.castShadow=!p.name.endsWith('capv');s.receiveShadow=true;man.add(s);if(p.name.startsWith('pom'))poms.push(s);if(p.name.startsWith('acc_')){s.userData.a=p.name.split('_')[1];s.visible=false;accs.push(s)}if(hst){styles[hst]=s;s.visible=false}
  }
  const show=k=>{if(!styles[k])k=Object.keys(styles)[0];for(const x in styles)styles[x].visible=x===k};show(opt.hair||'corto');
  scene.add(new HemisphereLight(0xffffff,0xc9ccd6,2.1));
  const sun=new DirectionalLight(0xffffff,2.3);sun.position.set(1.6,3.6,2.6);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.radius=4;sun.shadow.normalBias=.03;sun.shadow.bias=-.0005;
  Object.assign(sun.shadow.camera,{left:-1.5,right:1.5,top:1.6,bottom:-1.6,near:.5,far:8});scene.add(sun);
  const floor=new Mesh(new CircleGeometry(6,40),new ShadowMaterial({opacity:.16}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);
  const ren=new WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:!!opt.keep});ren.outputColorSpace=SRGBColorSpace;ren.shadowMap.enabled=true;ren.shadowMap.type=PCFShadowMap;ren.setPixelRatio(Math.min(2,devicePixelRatio||1));
  const cam=new PerspectiveCamera(26,1,.1,20);

  const props={},pm=new MeshStandardMaterial({color:0xc6ccd8,roughness:.9}),box=(g,w,h,d,x,y,z)=>{const m=new Mesh(new BoxGeometry(w,h,d),pm);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;g.add(m)};
  for(const n of ['wall','box','chair','bench','medal','wallf','chairl']){const g=props[n]=new Group();g.visible=false;scene.add(g)}
  box(props.wall,1.15,1.75,.06,0,.875,-.40);props.wall.children[0].castShadow=false;box(props.box,.62,.36,.44,0,.18,.50);
  box(props.chair,.56,.05,.42,0,.415,-.42);box(props.chair,.56,.42,.04,0,.72,-.62);for(const x of [-.25,.25])for(const z of [-.24,-.61])box(props.chair,.04,.39,.04,x,.195,z);
  box(props.wallf,1.15,1.75,.06,0,.875,.645);props.wallf.children[0].castShadow=false; // pared de frente
  box(props.chairl,.40,.05,.44,.67,.435,.04);box(props.chairl,.04,.58,.44,.46,.72,.04);for(const x of [.49,.84])for(const z of [-.15,.23])box(props.chairl,.04,.41,.04,x,.205,z); // silla al costado, para agarrarse del respaldo
  box(props.bench,.70,.07,.36,0,.405,0);for(const x of [-.30,.30])box(props.bench,.06,.37,.30,x,.185,0);
  { // medalla con cinta para la entrega
    const g=props.medal,mk=(ge,c,r=.5,mt=0)=>{const m=new Mesh(ge,new MeshStandardMaterial({color:c,roughness:r,metalness:mt}));m.castShadow=true;g.add(m);return m};
    const d=mk(new CylinderGeometry(.062,.062,.014,40),0xffc83a,.32,.25);d.rotation.x=PI/2;d.position.set(0,-.115,0);const i=mk(new CylinderGeometry(.046,.046,.018,40),0xffe08a,.35,.2);i.rotation.x=PI/2;i.position.set(0,-.115,0);
    for(const x of [-1,1]){const b=mk(new BoxGeometry(.026,.125,.006),x<0?0x27324d:0xff3b2f,.9);b.position.set(.043*x,-.012,0);b.rotation.z=-.68*x}}
  const pos={},Q={},put=(n,p,q)=>{pos[n]=p;Q[n]=q;const b=bones[ix[n]];b.position.copy(p);b.quaternion.copy(q)};
  const child=(par,n)=>J[n].clone().sub(J[par]).applyQuaternion(Q[par]).add(pos[par]);
  const pole0=(a,b,c)=>{const d=J[c].clone().sub(J[a]).normalize(),e=J[b].clone().sub(J[a]);return e.addScaledVector(d,-e.dot(d))};
  const seg=(a,b)=>J[b].clone().sub(J[a]);
  function limb(a,b,c,target,pole){ // dos huesos con codo o rodilla hacia "pole"
    const A=pos[a]||null,l1=seg(a,b).length(),l2=seg(b,c).length(),d=target.clone().sub(A);let L=Math.min(d.length(),(l1+l2)*.9995);d.normalize();
    const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x)),p=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();
    const B=A.clone().addScaledVector(d,x).addScaledVector(p,h),C=A.clone().addScaledVector(d,L),h0=pole0(a,b,c);
    put(a,A,turn(seg(a,b),h0,B.clone().sub(A),p));put(b,B,turn(seg(b,c),h0,C.clone().sub(B),p));return C}
  const palm0={};for(const s of 'LR'){const n=seg('hand'+s,'tip'+s).cross(seg('kn5'+s,'kn2'+s)).normalize();if(n.x*(s==='L'?-1:1)<0)n.negate();palm0[s]=n}
  const curl0=(s,d)=>{const ax=seg('kn5'+s,'kn2'+s).normalize(),q=new Quaternion().setFromAxisAngle(ax,d*R);const t=seg('hand'+s,'tip'+s);if(t.clone().applyQuaternion(q).sub(t).dot(palm0[s])*d<0)q.invert();put('fing'+s,child('hand'+s,'fing'+s),Q['hand'+s].clone().multiply(q))};
  const curl=(s,d,pz=0)=>{if(pz)d=mix(d,88,pz);curl0(s,d);if(!J['d21'+s])return; // coaches: cada dedo con sus tres falanges y el pulgar
    const H=Q['hand'+s],ax=seg('kn5'+s,'kn2'+s).normalize(),sg=(()=>{const t=seg('hand'+s,'tip'+s),q=new Quaternion().setFromAxisAngle(ax,.3);return t.clone().applyQuaternion(q).sub(t).dot(palm0[s])<0?-1:1})();
    const a=Math.max(-6,d),fist=ss(45,85,d);
    const nv=ax.clone().cross(seg('hand'+s,'tip'+s)).normalize();for(let f=2;f<=5;f++){const up=pz&&f<4,a=up?mix(Math.max(-6,d),0,pz):Math.max(-6,d);let q=H.clone(),par='hand';if(up){const sp=new Quaternion().setFromAxisAngle(nv,(f===2?1:-1)*11*R*pz);const t=seg('d'+f+'1'+s,'e'+f+s);if(t.clone().applyQuaternion(sp).sub(t).dot(seg('kn5'+s,'kn2'+s))*(f===2?1:-1)<0)sp.invert();q.multiply(sp)}for(let p=1;p<=3;p++){q=q.clone().multiply(new Quaternion().setFromAxisAngle(ax,sg*R*(a<0?a*.4:a*[.93,1.08,.52][p-1]+(p===1?(f-2)*1.5*fist:0))));const n='d'+f+p+s;put(n,child(par+(par==='hand'?s:''),n),q);par=n}}
    const t0=seg('d11'+s,'e1'+s).normalize(),ac=seg('kn2'+s,'kn5'+s).normalize(),fw=seg('hand'+s,'tip'+s).normalize(),tg=ac.clone().multiplyScalar(.50).addScaledVector(fw,.62).addScaledVector(palm0[s],.62).normalize(),k=Math.min(1,Math.max(0,d)/85);
    const q1=new Quaternion().slerp(new Quaternion().setFromUnitVectors(t0,tg),.25*Math.min(1,k*2)*(1-fist)+.80*fist),b2=fw.clone().multiplyScalar(-.15).add(ac).normalize(),ax2=tg.clone().cross(b2).normalize();
    let q=H.clone().multiply(q1);put('d11'+s,child('hand'+s,'d11'+s),q);
    const bend=x=>new Quaternion().setFromAxisAngle(ax2.clone().applyQuaternion(q1.clone().invert()),x*R*fist);
    q=q.clone().multiply(bend(34));put('d12'+s,child('d11'+s,'d12'+s),q);q=q.clone().multiply(bend(38));put('d13'+s,child('d12'+s,'d13'+s),q)};
  let jawA=0,lastP=null,frz=null,blT=0,sy=0,sd=0;
  function apply(P){
    let hipQ,hip;const feet={};
    const foot=(s,f)=>{const q=rot(0,f.yaw,0).multiply(rot(f.pitch,0,0)),toe=V(f.at[0],f.at[1]+J['toe'+s].y,f.at[2]);feet[s]={q,tq:rot(0,f.yaw,0).multiply(rot(Math.max(0,f.pitch-(f.max??75))*.5,0,0)),an:seg('toe'+s,'foot'+s).applyQuaternion(q).add(toe),pole:f.pole};if(f.an&&f.e){feet[s].an.lerp(V(...f.an),f.e);feet[s].tq.slerp(q,f.e)}};
    if(P.plank){const th=(P.roll||0)*R,k=Math.min(1,Math.abs(P.roll||0)/85),spin=new Quaternion().setFromAxisAngle(V(0,0,1),th);
      for(const s of 'LR'){foot(s,{at:[(s==='L'?1:-1)*.10,0,P.z],yaw:0,pitch:78,max:90});const f=feet[s];f.q=spin.clone().multiply(f.q);f.tq=spin.clone().multiply(rot(78*k,0,0).multiply(f.tq));f.an.y=mix(f.an.y,.062,k)}
      const a0=J.footL.clone();a0.x=0;const sh=J.uarmL.clone();sh.x=0;const l=sh.clone().sub(a0),L=l.length(),an=feet.L.an.clone();an.x=0;
      const uy=(P.plank-an.y)/L,ux=(P.sx||0)/L,u=V(ux,uy,Math.sqrt(1-uy*uy-ux*ux));
      hipQ=turn(l,V(0,0,1),u,V(sin(th),-Math.cos(th),0));hip=J.hips.clone().sub(a0).applyQuaternion(hipQ).add(an);if(P.sag)hip.y-=P.sag;if(P.footL)foot('L',P.footL);if(P.footR)foot('R',P.footR)}
    else{if(P.footL)foot('L',P.footL);if(P.footR)foot('R',P.footR);hipQ=rot(...P.hipR);hip=V(...P.hip);
      if(P.fit!==false)for(const s of 'LR'){if(!feet[s]||P['leg'+s])continue;const o=J['thigh'+s].clone().sub(J.hips).applyQuaternion(hipQ),a=feet[s].an,Lm=(seg('thigh'+s,'shin'+s).length()+seg('shin'+s,'foot'+s).length())*.995,dx=hip.x+o.x-a.x,dz=hip.z+o.z-a.z,h=Lm*Lm-dx*dx-dz*dz;hip.y=Math.min(hip.y,a.y-o.y+Math.sqrt(Math.max(.01,h)))}}
    put('hips',hip,hipQ);
    const sp=P.spine||[0,0,0];put('spine',child('hips','spine'),hipQ.clone().multiply(rot(...sp.map(v=>v*.5))));put('chest',child('spine','chest'),hipQ.clone().multiply(rot(...sp)));
    const nk=P.neck||[0,0,0];put('neck',child('chest','neck'),Q.chest.clone().multiply(rot(...nk.map(v=>v*.5))));put('head',child('neck','head'),Q.chest.clone().multiply(rot(...nk)));if(J.jaw)put('jaw',child('head','jaw'),Q.head.clone().multiply(rot(jawA,0,0)));
    for(const s of 'LR'){const sg=s==='L'?1:-1;
      pos['thigh'+s]=child('hips','thigh'+s);const LG=P['leg'+s];
      if(LG){ // pierna por direcciones: muslo (w) y pantorrilla (k)
        const w=V(...LG.w).normalize(),k=V(...LG.k).normalize(),l1=seg('thigh'+s,'shin'+s).length(),l2=seg('shin'+s,'foot'+s).length(),K=w.clone().multiplyScalar(l1),C=K.clone().addScaledVector(k,l2),d=C.clone().normalize(),fr=LG.p?V(...LG.p):V(0,0,1).applyQuaternion(hipQ);
        const off=K.addScaledVector(d,-K.dot(d));fr.addScaledVector(d,-fr.dot(d));if(fr.lengthSq()<.01)fr.copy(V(0,1,0));off.addScaledVector(fr.normalize(),.03);
        const an=limb('thigh'+s,'shin'+s,'foot'+s,C.add(pos['thigh'+s]),off);put('foot'+s,an,Q['shin'+s].clone().multiply(rot(LG.pt,0,0)));put('toe'+s,child('foot'+s,'toe'+s),Q['foot'+s].clone())}
      else{const fp=feet[s].pole,kn=fp?V(...fp):P.knee?V(P.knee[0]*sg,P.knee[1],P.knee[2]):V(.12*sg,0,1);if(P.plank&&!fp)kn.applyQuaternion(hipQ);
        limb('thigh'+s,'shin'+s,'foot'+s,feet[s].an,kn);put('foot'+s,feet[s].an,feet[s].q);put('toe'+s,child('foot'+s,'toe'+s),feet[s].tq)}
      armDo(s,sg,P['arm'+s],P)}}
  function armDo(s,sg,A,P){ // mix: dos poses del brazo unidas girando cada articulación, sin vueltas raras
      if(A.mix){const [a,b,t]=A.mix;if(t<=0)return armDo(s,sg,a,P);if(t>=1)return armDo(s,sg,b,P);const N=['clav','uarm','farm','hand'],par=['chest','clav'+s,'uarm'+s,'farm'+s];
        const loc=()=>N.map((n,i)=>Q[par[i]].clone().invert().multiply(Q[n+s])),ca=armDo(s,sg,a,P),la=loc(),cb=armDo(s,sg,b,P),lb=loc();
        N.forEach((n,i)=>put(n+s,child(par[i],n+s),Q[par[i]].clone().multiply(la[i].slerp(lb[i],t))));const c=[mix(ca[0],cb[0],t),mix(ca[1],cb[1],t)];curl(s,...c);return c}
      const fk=A.abd!==undefined;let lift=fk?Math.max(0,A.abd-70)*.32:0;
      if(!fk&&A.at&&!A.hipAt){const s0=child('chest','uarm'+s),tg=V(...A.at);if(A.free)tg.lerp(V(...A.dir).multiplyScalar(.495).add(s0),A.free);if(A.e)tg.lerp(s0,A.e);tg.sub(s0);const u=tg.dot(V(0,1,0).applyQuaternion(Q.chest))/.5;lift=30*ss(.15,1,u)}
      put('clav'+s,child('chest','clav'+s),Q.chest.clone().multiply(rot(0,P.plank?-6*sg:0,lift*sg)));pos['uarm'+s]=child('clav'+s,'uarm'+s);
      if(fk){ // brazo por ángulos: apertura, adelante y codo
        const fw=Math.min(1,Math.max(0,A.fwd/70)),fs=fw*fw*(3-2*fw),q=Q.chest.clone().slerp(new Quaternion(),fs); // al ir adelante, el brazo se guía por el piso y no por el torso
        const base=V(Math.sin(A.abd*R)*sg*Math.cos(A.fwd*R),-Math.cos(A.abd*R)*Math.cos(A.fwd*R),Math.sin(A.fwd*R));
        const up=base.clone().applyQuaternion(q).normalize();
        // el codo dobla hacia adelante con el brazo abajo y hacia la cabeza con el brazo arriba
        const k=Math.min(1,Math.max(0,(A.abd-30)/90)),bendTo=V(-sg*.15*(1-k)-sg*.6*k,k*.8+fs*.8,1-k*.75).applyQuaternion(q);bendTo.addScaledVector(up,-bendTo.dot(up)).normalize();
        const l1=seg('uarm'+s,'farm'+s).length(),l2=seg('farm'+s,'hand'+s).length(),el=pos['uarm'+s].clone().addScaledVector(up,l1),fd=up.clone().multiplyScalar(Math.cos(A.bend*R)).addScaledVector(bendTo,Math.sin(A.bend*R));
        const h=limb('uarm'+s,'farm'+s,'hand'+s,el.addScaledVector(fd,l2),bendTo.negate());
        put('hand'+s,h,Q['farm'+s].clone());curl(s,22);return [22,0]
        }
      else{const S0=pos['uarm'+s],pl=V(...A.pole);let wr;if(A.loc)pl.applyQuaternion(Q.chest);
        if(A.head){pl.x*=sg;pl.applyQuaternion(Q.chest);wr=V(A.head[0]*sg,A.head[1],A.head[2]).applyQuaternion(Q.head).add(pos.head)}
        else if(A.hipAt){pl.x*=sg;pl.applyQuaternion(Q.hips);wr=V(A.hipAt[0]*sg,A.hipAt[1],A.hipAt[2]).applyQuaternion(Q.hips).add(pos.hips)}
        else{wr=V(...A.at);if(A.ch&&A.e)wr.lerp(V(...A.ch).applyQuaternion(Q.chest).add(pos.chest),A.e);if(A.free)wr.lerp(V(...A.dir).multiplyScalar(.495).add(S0),A.free)}
        const h=limb('uarm'+s,'farm'+s,'hand'+s,wr,pl),fq=Q['farm'+s].clone();let q=fq;
        if(A.head)q=turn(seg('hand'+s,'tip'+s),palm0[s],V(-.75*sg,.35,-.55).applyQuaternion(Q.head),V(-.6*sg,-.1,.8).applyQuaternion(Q.head));
        else if(A.hipAt)q=turn(seg('hand'+s,'tip'+s),palm0[s],V(-.12*sg,-.55,.8).applyQuaternion(Q.hips),V(-1*sg,-.15,-.15).applyQuaternion(Q.hips));
        else if(A.fing){const fg=V(...A.fing),pn=V(...A.palm),ro=(P.roll||0)*R;if(A.loc){fg.applyQuaternion(Q.chest);pn.applyQuaternion(Q.chest)}if(A.fing2&&A.e){fg.normalize().lerp(V(...A.fing2).applyQuaternion(Q.chest),A.e);pn.lerp(V(...A.palm2).applyQuaternion(Q.chest),A.e)}if(A.free&&P.roll){fg.normalize().lerp(V(...A.dir),A.free);pn.lerp(V(sin(ro),-Math.cos(ro),0),A.free)}q=turn(seg('hand'+s,'tip'+s),palm0[s],fg,pn)}
        put('hand'+s,h,q);const c=[A.curl??(A.fing?mix(-6,8,A.free||0):25),A.pz||0];curl(s,...c);return c}
    }
  // colas de pelo (una atrás o dos a los costados): gravedad e inercia
  const tails=[['tail',[0,-.93,-.36],[0,0,-1],.14],['tailL',[.34,-.93,-.10],[.94,0,-.34],.30],['tailR',[-.34,-.93,-.10],[-.94,0,-.34],.30]].filter(a=>J[a[0]]).map(([n,t,o,mn])=>({n,T0:V(...t).normalize(),o:V(...o),mn,d:V(0,-1,0),p:V(0,0,0)}));let tinit=false;
  const capas=['capa1','capa2','capa3'].filter(n=>J[n]).map((n,i,a)=>({n,par:i?a[i-1]:'chest',T0:(i<2?seg(n,a[i+1]):V(0,-1,-.03)).normalize(),d:V(0,-1,0),p:V(0,0,0)}));
  function capa(){capas.forEach((T,i)=>{ // capa: tres tramos con peso, inercia y un poco de viento
    const p=child(T.par,T.n),B=Q[i?'hips':'chest'],hb=V(0,0,-1).applyQuaternion(B),t=performance.now()/1000,w=.10+.05*i+(.05+.05*i)*sin(t*2.1-i*1.1)+.03*sin(t*3.7-i*1.6);
    const goal=V(.05*sin(t*1.3-i),-1,0).addScaledVector(hb,w);if(tinit)goal.addScaledVector(p.clone().sub(T.p),-7);
    const b=goal.dot(hb),mn=.07;if(b<mn)goal.addScaledVector(hb,mn-b);goal.normalize();T.d.lerp(goal,tinit?.13-.025*i:1).normalize();T.p.copy(p);
    put(T.n,p,turn(T.T0,V(0,0,-1),T.d,hb))})}
  function tail(){for(const T of tails){
    const p=child('head',T.n),hb=T.o.clone().applyQuaternion(Q.head),hu=V(0,1,0).applyQuaternion(Q.head),goal=T.T0.clone().applyQuaternion(Q.head).multiplyScalar(.35).add(V(0,-.75,0));
    if(tinit)goal.addScaledVector(p.clone().sub(T.p),-9);
    const b=goal.dot(hb),mn=T.mn;if(b<mn){goal.addScaledVector(hb,mn-b);if(T.n==='tail')goal.addScaledVector(V(1,0,0).applyQuaternion(Q.head),Math.min(.45,(mn-b)*.6)).addScaledVector(hu,-.25*Math.min(1,mn-b))}goal.normalize(); // nunca atraviesa la cabeza
    const lim=Math.min(1,Math.max(0,(p.y-.045)/.23));if(goal.y<-lim){const hz=V(goal.x,0,goal.z);if(hz.length()<.15)hz.addScaledVector(V(hu.x,0,hu.z),.5);hz.normalize().multiplyScalar(Math.sqrt(1-lim*lim));goal.set(hz.x,-lim,hz.z)} // ni el piso
    T.d.lerp(goal,tinit?.16:1).normalize();T.p.copy(p);
    const h=hb.clone();if(Math.abs(h.dot(T.d))>.97)h.copy(hu);put(T.n,p,turn(T.T0,T.o,T.d,h))}capa();tinit=true}
  let cur=null,yaw=0,W=0,H=0,near=false,side=false;
  function frame(m){ // encuadre automático: todo el movimiento entra en el círculo
    const a=m.view[0]*R,e=m.view[1]*R,rt=V(Math.cos(a),0,-sin(a)),bk=V(sin(a)*Math.cos(e),sin(e),Math.cos(a)*Math.cos(e)),up=bk.clone().cross(rt),pts=[];
    const fl=m.follow||[0,0];for(let i=0;i<=24;i++){apply(m.pose(i/24,J));const q0=pts.length;for(const n of ['head','fingL','fingR','toeL','toeR','footL','footR','shinL','shinR','farmL','farmR','hips','chest'])pts.push(pos[n].clone());pts.push(V(0,.17,.03).applyQuaternion(Q.head).add(pos.head));for(let j=q0;j<pts.length;j++){pts[j].y-=fl[0]*pos.hips.y;pts[j].z-=fl[1]*pos.hips.z}}
    if(m.prop==='bench')for(const x of [-.35,.35])for(const y of [0,.44])pts.push(V(x,y,m.propZ));
    let c=pts.reduce((s,p)=>s.add(p),V(0,0,0)).multiplyScalar(1/pts.length);const pr=p=>{const d=p.clone().sub(c);return [d.dot(rt),d.dot(up)]};let r=0;
    for(let i=0;i<300;i++){let far=0,f=null;for(const p of pts){const q=pr(p),l=Math.hypot(...q);if(l>far){far=l;f=q}}r=far;c.addScaledVector(rt,f[0]*.5/(i+2)).addScaledVector(up,f[1]*.5/(i+2))}
    m.c=c;m.dist=Math.max(3.4,(r+.13)/Math.tan(13*R)+.25)}
  function set(k){cur=MOVES[k];yaw=0;side=false;tinit=false;frz=null;lastP=null;for(const n in props)props[n].visible=!!cur&&cur.prop===n;if(!cur)return;props.bench.position.z=cur.propZ||0;if(!cur.dist)frame(cur);apply(cur.pose(0,J));}
  function render(t){if(!cur)return;for(const x of poms)x.visible=!cur.nopom;const w=canvas.clientWidth,h=canvas.clientHeight;if(w!==W||h!==H){W=w;H=h;ren.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
    {let P=side?mir(cur.pose(t,J)):cur.pose(t,J);if(frz){const b=(performance.now()-blT)/380;if(b<1){const k=ss(0,1,b),P1=lerpP(frz,P,k);if(J.d21L)for(const n of ['armL','armR'])P1[n]=mx(frz[n],P[n],k);P=P1}else frz=null}lastP=P;apply(P)}tail();if(cur.prop==='chairl')props.chairl.scale.x=side?-1:1;if(cur.prop==='medal'){props.medal.position.copy(pos.fingL).add(pos.fingR).multiplyScalar(.5).add(V(0,.035,.03));props.medal.rotation.set(-.12,0,0)}const a=((side?-1:1)*cur.view[0]+yaw)*R,e=cur.view[1]*R,d=sd||cur.dist,cy=sd?sy:cur.y;
    cam.position.set(Math.sin(a)*Math.cos(e)*d,cy+Math.sin(e)*d,Math.cos(a)*Math.cos(e)*d+(cur.z||0));if(near){const c=pos.head.clone();c.y+=.07;cam.position.set(Math.sin(a)*1.5,.12,Math.cos(a)*1.5).add(c);cam.lookAt(c)}else if(cur.c){const cc=cur.c.clone();if(side)cc.x=-cc.x;if(cur.follow){cc.y+=cur.follow[0]*pos.hips.y;cc.z+=cur.follow[1]*pos.hips.z}cam.position.set(Math.sin(a)*Math.cos(e)*d,Math.sin(e)*d,Math.cos(a)*Math.cos(e)*d).add(cc);cam.lookAt(cc)}else cam.lookAt(0,cy,cur.z||0);ren.render(scene,cam)}
  const phase=now=>{if(!cur)return 0;const p=(now/1000/cur.s)%1;if(cur.cyc)return p;const tri=p<.5?p*2:2-p*2,u=Math.min(1,Math.max(0,(tri-.06)/.88));return .5-.5*Math.cos(Math.PI*u)};
  return {canvas,set,render,phase,color(k,c){col[k]=c;mats[k]&&mats[k].color.set(c);if(mats.buzz)mats.buzz.color.set(col.hair).lerp(mats.skin.color,.28);if(k==='hair'&&mats.brow)mats.brow.color.set(c)},pattern(n){uPat.value=n;if(mats.shirt){mats.shirt.metalness=n===8?.35:0;mats.shirt.roughness=n===8?.32:.85}},shine(k,on){if(mats[k]){mats[k].metalness=on?.35:0;mats[k].roughness=on?.32:.85}},wear(set){accs.forEach(x=>x.visible=set.includes(x.userData.a));uCut.value=set.includes('gorra')?1:set.includes('vincha')?2:0},hair:show,styles:()=>Object.keys(styles),quat:n=>Q[n]?Q[n].toArray():[0,0,0,1],pose(t){apply(cur.pose(t,J))},dispose(){ren.dispose();ren.forceContextLoss()},side(v){side=!!v},go(k){if(!cur||!lastP){set(k);return}frz=lastP;blT=performance.now();const y=yaw;cur=MOVES[k];for(const n in props)props[n].visible=cur.prop===n;yaw=y},shot(y,d){sy=y;sd=d},close(v){near=v},talk(a){jawA=a},info:k=>MOVES[k],joint:n=>pos[n].toArray(),spin(d){yaw+=d},cam:(y,d)=>{cur={...cur,y,dist:d}},ready:true};
}
