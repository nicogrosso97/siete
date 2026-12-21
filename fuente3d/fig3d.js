import {BoxGeometry,WebGLRenderer,Scene,PerspectiveCamera,Group,Bone,Skeleton,SkinnedMesh,Mesh,BufferGeometry,BufferAttribute,MeshStandardMaterial,HemisphereLight,DirectionalLight,CircleGeometry,ShadowMaterial,Vector3,Quaternion,Matrix4,Euler,PCFShadowMap,DoubleSide,SRGBColorSpace} from 'three';
const V=(x,y,z)=>new Vector3(x,y,z),R=Math.PI/180,mix=(a,b,t)=>a+(b-a)*t;
const rot=(x=0,y=0,z=0)=>new Quaternion().setFromEuler(new Euler(x*R,y*R,z*R,'YXZ'));
const basis=(d,h)=>{const y=d.clone().normalize(),z=h.clone().addScaledVector(y,-h.dot(y)).normalize(),x=y.clone().cross(z);return new Quaternion().setFromRotationMatrix(new Matrix4().makeBasis(x,y,z))};
const turn=(d0,h0,d1,h1)=>basis(d1,h1).multiply(basis(d0,h0).invert());
export const COLORS={skin:0xe0a57c,shirt:0xff3b2f,shorts:0x27324d,sock:0xf4f4f4,shoe:0x2f3542,sole:0xffffff,hair:0x3d2517,brow:0x3d2517};

/* ---------- posturas: cada ejercicio es una función de t (0 a 1) ---------- */
const arm=(abd,fwd,bend)=>({abd,fwd,bend});
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},sin=Math.sin,PI=Math.PI;
const mir=P=>{const f=v=>v&&[-v[0],v[1],v[2]],arm=a=>{if(!a)return a;if(a.hipAt||a.head)return a;const o={...a};for(const k of ['at','pole','fing','palm','dir'])if(a[k])o[k]=f(a[k]);return o},ft=a=>a&&{...a,at:f(a.at),yaw:-(a.yaw||0)},eu=v=>v&&[v[0],-v[1],-v[2]];
  return {...P,hip:f(P.hip),hipR:eu(P.hipR),spine:eu(P.spine),neck:eu(P.neck),armL:arm(P.armR),armR:arm(P.armL),footL:ft(P.footR),footR:ft(P.footL),roll:-(P.roll||0),sx:-(P.sx||0)}};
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

export const has=k=>!!MOVES[k];
export async function makeFigure(canvas,url,opt={}){
  const buf=await fetch(url).then(r=>{if(!r.ok)throw Error('no se pudo bajar el modelo');return r.arrayBuffer()});
  const hl=new DataView(buf).getUint32(0,true),head=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,hl))),o=4+hl;
  const J={};for(const k in head.joints)J[k]=V(...head.joints[k]);J.hipY=J.hips.y;
  const names=head.bones,ix=Object.fromEntries(names.map((n,i)=>[n,i]));
  const bones=names.map(()=>new Bone()),inv=names.map(n=>new Matrix4().makeTranslation(-J[n].x,-J[n].y,-J[n].z));
  const skel=new Skeleton(bones,inv),scene=new Scene(),man=new Group();bones.forEach(b=>man.add(b));scene.add(man);
  const styles={},mats={},col={...COLORS,...opt.colors};
  for(const p of head.parts){
    const hst=p.name.startsWith('hair_')?p.name.slice(5):null;if(hst)p.name='hair';
    const g=new BufferGeometry();let m;const q=new Int16Array(buf,o+p.p,p.nv*3),f=new Float32Array(p.nv*3);for(let i=0;i<f.length;i++)f[i]=q[i]/16000;
    g.setAttribute('position',new BufferAttribute(f,3));
    g.setAttribute('skinIndex',new BufferAttribute(new Uint8Array(buf,o+p.i,p.nv*4),4));
    g.setAttribute('skinWeight',new BufferAttribute(new Uint8Array(buf,o+p.w,p.nv*4),4,true));
    g.setIndex(new BufferAttribute(new Uint16Array(buf.slice(o+p.t,o+p.t+p.nt*6)),1));g.computeVertexNormals();
    const eye=p.name.startsWith('eye');m=new MeshStandardMaterial({color:eye?0xffffff:col[p.name],roughness:eye?.25:p.name==='skin'?.62:.85,side:/shirt|shorts/.test(p.name)?DoubleSide:0});
    const bias={shirt:.022,shorts:.012,sock:.008,shoe:.014,sole:.02,hair:.012,brow:.01}[p.name];
    if(bias)m.onBeforeCompile=sh=>{ // la ropa siempre gana por milímetros a lo que tiene debajo
      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;').replace('#include <project_vertex>','#include <project_vertex>\nvRest=position;vec4 pb=projectionMatrix*vec4(mvPosition.xyz-normalize(mvPosition.xyz)*'+bias.toFixed(4)+',1.);gl_Position.z=pb.z/pb.w*gl_Position.w;');
      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;');
      if(p.name==='hair')sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nfloat hs=sin(vRest.x*520.+sin(vRest.z*60.)*1.6)*.5+sin(vRest.x*230.+vRest.y*40.)*.5;diffuseColor.rgb*=1.1+.22*hs;');
    };m.customProgramCacheKey=()=>p.name;
    if(eye){ // iris y pupila pintados por posición
      const c=new Float32Array(p.nv*3),mid=V(0,0,0);let zm=-9;for(let i=0;i<p.nv;i++){mid.x+=f[i*3]/p.nv;mid.y+=f[i*3+1]/p.nv;zm=Math.max(zm,f[i*3+2])}
      for(let i=0;i<p.nv;i++){const d=Math.hypot(f[i*3]-mid.x,f[i*3+1]-mid.y),front=f[i*3+2]>zm-.012;const v=front&&d<.0075?[.05,.03,.02]:[.95,.95,.95];c.set(v,i*3)}
      g.setAttribute('color',new BufferAttribute(c,3));m.vertexColors=true}
    if(hst==='rapado'){p.name='buzz';m.color.set(col.hair).lerp(m.color.clone().set(col.skin),.28)}else if(hst&&mats.hair)m=mats.hair;mats[p.name]=m;const s=new SkinnedMesh(g,m);s.bind(skel,new Matrix4());s.frustumCulled=false;s.castShadow=true;s.receiveShadow=true;man.add(s);if(hst){s.visible=hst===(opt.hair||'corto');styles[hst]=s}
  }
  scene.add(new HemisphereLight(0xffffff,0xc9ccd6,2.1));
  const sun=new DirectionalLight(0xffffff,2.3);sun.position.set(1.6,3.6,2.6);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.radius=4;sun.shadow.normalBias=.03;sun.shadow.bias=-.0005;
  Object.assign(sun.shadow.camera,{left:-1.5,right:1.5,top:1.6,bottom:-1.6,near:.5,far:8});scene.add(sun);
  const floor=new Mesh(new CircleGeometry(6,40),new ShadowMaterial({opacity:.16}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);
  const ren=new WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:!!opt.keep});ren.outputColorSpace=SRGBColorSpace;ren.shadowMap.enabled=true;ren.shadowMap.type=PCFShadowMap;ren.setPixelRatio(Math.min(2,devicePixelRatio||1));
  const cam=new PerspectiveCamera(26,1,.1,20);

  const props={},pm=new MeshStandardMaterial({color:0xc6ccd8,roughness:.9}),box=(g,w,h,d,x,y,z)=>{const m=new Mesh(new BoxGeometry(w,h,d),pm);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;g.add(m)};
  for(const n of ['wall','box','chair']){const g=props[n]=new Group();g.visible=false;scene.add(g)}
  box(props.wall,1.15,1.75,.06,0,.875,-.40);props.wall.children[0].castShadow=false;box(props.box,.62,.36,.44,0,.18,.50);
  box(props.chair,.56,.05,.42,0,.415,-.42);box(props.chair,.56,.42,.04,0,.72,-.62);for(const x of [-.25,.25])for(const z of [-.24,-.61])box(props.chair,.04,.39,.04,x,.195,z);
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
  const curl=(s,d)=>{const ax=seg('kn5'+s,'kn2'+s).normalize(),q=new Quaternion().setFromAxisAngle(ax,d*R);const t=seg('hand'+s,'tip'+s);if(t.clone().applyQuaternion(q).sub(t).dot(palm0[s])*d<0)q.invert();put('fing'+s,child('hand'+s,'fing'+s),Q['hand'+s].clone().multiply(q))};
  function apply(P){
    let hipQ,hip;const feet={};
    const foot=(s,f)=>{const q=rot(0,f.yaw,0).multiply(rot(f.pitch,0,0)),toe=V(f.at[0],f.at[1]+J['toe'+s].y,f.at[2]);feet[s]={q,tq:rot(0,f.yaw,0).multiply(rot(Math.max(0,f.pitch-(f.max??75))*.5,0,0)),an:seg('toe'+s,'foot'+s).applyQuaternion(q).add(toe)}};
    if(P.plank){const th=(P.roll||0)*R,k=Math.min(1,Math.abs(P.roll||0)/85),spin=new Quaternion().setFromAxisAngle(V(0,0,1),th);
      for(const s of 'LR'){foot(s,{at:[(s==='L'?1:-1)*.10,0,P.z],yaw:0,pitch:78,max:90});const f=feet[s];f.q=spin.clone().multiply(f.q);f.tq=spin.clone().multiply(rot(78*k,0,0).multiply(f.tq));f.an.y=mix(f.an.y,.062,k)}
      const a0=J.footL.clone();a0.x=0;const sh=J.uarmL.clone();sh.x=0;const l=sh.clone().sub(a0),L=l.length(),an=feet.L.an.clone();an.x=0;
      const uy=(P.plank-an.y)/L,ux=(P.sx||0)/L,u=V(ux,uy,Math.sqrt(1-uy*uy-ux*ux));
      hipQ=turn(l,V(0,0,1),u,V(sin(th),-Math.cos(th),0));hip=J.hips.clone().sub(a0).applyQuaternion(hipQ).add(an)}
    else{foot('L',P.footL);foot('R',P.footR);hipQ=rot(...P.hipR);hip=V(...P.hip);
      if(P.fit!==false)for(const s of 'LR'){const o=J['thigh'+s].clone().sub(J.hips).applyQuaternion(hipQ),a=feet[s].an,Lm=(seg('thigh'+s,'shin'+s).length()+seg('shin'+s,'foot'+s).length())*.995,dx=hip.x+o.x-a.x,dz=hip.z+o.z-a.z,h=Lm*Lm-dx*dx-dz*dz;hip.y=Math.min(hip.y,a.y-o.y+Math.sqrt(Math.max(.01,h)))}}
    put('hips',hip,hipQ);
    const sp=P.spine||[0,0,0];put('spine',child('hips','spine'),hipQ.clone().multiply(rot(...sp.map(v=>v*.5))));put('chest',child('spine','chest'),hipQ.clone().multiply(rot(...sp)));
    const nk=P.neck||[0,0,0];put('neck',child('chest','neck'),Q.chest.clone().multiply(rot(...nk.map(v=>v*.5))));put('head',child('neck','head'),Q.chest.clone().multiply(rot(...nk)));
    for(const s of 'LR'){const sg=s==='L'?1:-1;
      const kn=(P.knee?V(P.knee[0]*sg,P.knee[1],P.knee[2]):V(.12*sg,0,1));if(P.plank)kn.applyQuaternion(hipQ);
      pos['thigh'+s]=child('hips','thigh'+s);limb('thigh'+s,'shin'+s,'foot'+s,feet[s].an,kn);
      put('foot'+s,feet[s].an,feet[s].q);put('toe'+s,child('foot'+s,'toe'+s),feet[s].tq);
      const A=P['arm'+s],fk=A.abd!==undefined,lift=fk?Math.max(0,A.abd-70)*.32:0;
      put('clav'+s,child('chest','clav'+s),Q.chest.clone().multiply(rot(0,P.plank?-6*sg:0,lift*sg)));pos['uarm'+s]=child('clav'+s,'uarm'+s);
      if(fk){ // brazo por ángulos: apertura, adelante y codo
        const fw=Math.min(1,Math.max(0,A.fwd/70)),fs=fw*fw*(3-2*fw),q=Q.chest.clone().slerp(new Quaternion(),fs); // al ir adelante, el brazo se guía por el piso y no por el torso
        const base=V(Math.sin(A.abd*R)*sg*Math.cos(A.fwd*R),-Math.cos(A.abd*R)*Math.cos(A.fwd*R),Math.sin(A.fwd*R));
        const up=base.clone().applyQuaternion(q).normalize();
        // el codo dobla hacia adelante con el brazo abajo y hacia la cabeza con el brazo arriba
        const k=Math.min(1,Math.max(0,(A.abd-30)/90)),bendTo=V(-sg*.15*(1-k)-sg*.6*k,k*.8+fs*.8,1-k*.75).applyQuaternion(q);bendTo.addScaledVector(up,-bendTo.dot(up)).normalize();
        const l1=seg('uarm'+s,'farm'+s).length(),l2=seg('farm'+s,'hand'+s).length(),el=pos['uarm'+s].clone().addScaledVector(up,l1),fd=up.clone().multiplyScalar(Math.cos(A.bend*R)).addScaledVector(bendTo,Math.sin(A.bend*R));
        const h=limb('uarm'+s,'farm'+s,'hand'+s,el.addScaledVector(fd,l2),bendTo.negate());
        put('hand'+s,h,Q['farm'+s].clone());curl(s,22);
        }
      else{const S0=pos['uarm'+s],pl=V(...A.pole);let wr;
        if(A.head){pl.x*=sg;pl.applyQuaternion(Q.chest);wr=V(A.head[0]*sg,A.head[1],A.head[2]).applyQuaternion(Q.head).add(pos.head)}
        else if(A.hipAt){pl.x*=sg;pl.applyQuaternion(Q.hips);wr=V(A.hipAt[0]*sg,A.hipAt[1],A.hipAt[2]).applyQuaternion(Q.hips).add(pos.hips)}
        else{wr=V(...A.at);if(A.free)wr.lerp(V(...A.dir).multiplyScalar(.495).add(S0),A.free)}
        const h=limb('uarm'+s,'farm'+s,'hand'+s,wr,pl),fq=Q['farm'+s].clone();let q=fq;
        if(A.head)q=turn(seg('hand'+s,'tip'+s),palm0[s],V(-.75*sg,.35,-.55).applyQuaternion(Q.head),V(-.6*sg,-.1,.8).applyQuaternion(Q.head));
        else if(A.hipAt)q=turn(seg('hand'+s,'tip'+s),palm0[s],V(-.12*sg,-.55,.8).applyQuaternion(Q.hips),V(-1*sg,-.15,-.15).applyQuaternion(Q.hips));
        else if(A.fing){const fg=V(...A.fing),pn=V(...A.palm),ro=(P.roll||0)*R;if(A.free){fg.normalize().lerp(V(...A.dir),A.free);pn.lerp(V(sin(ro),-Math.cos(ro),0),A.free)}q=turn(seg('hand'+s,'tip'+s),palm0[s],fg,pn)}
        put('hand'+s,h,q);curl(s,A.fing?mix(-6,8,A.free||0):25)}
    }}
  let cur=null,yaw=0,W=0,H=0,near=false;
  function set(k){cur=MOVES[k];yaw=0;for(const n in props)props[n].visible=!!cur&&cur.prop===n;if(cur)apply(cur.pose(0,J));}
  function render(t){if(!cur)return;const w=canvas.clientWidth,h=canvas.clientHeight;if(w!==W||h!==H){W=w;H=h;ren.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
    apply(cur.pose(t,J));const a=(cur.view[0]+yaw)*R,e=cur.view[1]*R,d=cur.dist;
    cam.position.set(Math.sin(a)*Math.cos(e)*d,cur.y+Math.sin(e)*d,Math.cos(a)*Math.cos(e)*d+(cur.z||0));if(near){const c=pos.head.clone();c.y+=.07;cam.position.set(Math.sin(a)*1.5,.12,Math.cos(a)*1.5).add(c);cam.lookAt(c)}else cam.lookAt(0,cur.y,cur.z||0);ren.render(scene,cam)}
  const phase=now=>{if(!cur)return 0;const p=(now/1000/cur.s)%1;if(cur.cyc)return p;const tri=p<.5?p*2:2-p*2,u=Math.min(1,Math.max(0,(tri-.06)/.88));return .5-.5*Math.cos(Math.PI*u)};
  return {canvas,set,render,phase,color(k,c){col[k]=c;mats[k]&&mats[k].color.set(c);if(mats.buzz)mats.buzz.color.set(col.hair).lerp(mats.skin.color,.28);if(k==='hair'&&mats.brow)mats.brow.color.set(c)},hair(k){for(const x in styles)styles[x].visible=x===k},close(v){near=v},info:k=>MOVES[k],joint:n=>pos[n].toArray(),spin(d){yaw+=d},cam:(y,d)=>{cur={...cur,y,dist:d}},ready:true};
}
