import os;PF='f_' if os.environ.get('M')=='female' else ''
s=open('shot.py').read();i=s.index("    ims=[]")
s=s[:i]+'''    T=dict(sitstand=.5,seatmarch=.25,kneeext=.25,seatarms=1,wallpush=.7,chairleg=1,chaircalf=1,onefoot=.5,tandem=.5,jj=1,wall=0,push=0,crunch=1,stepup=.12,squat=1,dips=1,plank=0,knees=.25,lunge=.25,pushrot=.35,side=0,march=.25,climb=0,burpee=.38,skater=0,butt=.25,starjump=1,boxing=.25,jumprope=.35,tuckjump=.5,lathop=1,squatjump=1,bridge=1,sbridge=1,calf=1,sumo=1,sq_hold=0,sidelunge=.25,revlunge=.25,curtsy=.25,glutekick=1,sideleg=1,bulgarian=1,sldl=1,kneepush=0,inclinepush=0,pike=.4,armcircles=0,plankup=.22,shouldertap=.2,inchworm=.25,bike=.25,legs=.6,russian=1,flutter=0,deadbug=.25,vup=1,sideplankdip=0,hollow=0,revcrunch=1,superman=1,birddog=.25,reach=.25,toetouch=1,quad=0,hamstring=1,catcow=1,cobra=1,childpose=0)
    import os
    os.makedirs('mini',exist_ok=True);n=0;ims=[]
    ks="sitstand seatmarch kneeext seatarms wallpush chairleg chaircalf onefoot tandem".split()
    for k in ks:
        u=g.evaluate("([k,t])=>{f.set(k);f.render(t);return document.getElementById('c').toDataURL('image/png')}",[k,T[k]])
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');w=Image.new('RGBA',im.size,'white');w.alpha_composite(im);w=w.convert('RGB').resize((220,220),Image.LANCZOS);w.save(f'mini/{PF}{k}.webp',quality=80);n+=os.path.getsize(f'mini/{PF}{k}.webp');ims.append(w)
    print('miniaturas',len(ks),n)
    o=Image.new('RGB',(220*10,220*7),'white')
    for i,m in enumerate(ims):o.paste(m,(i%10*220,i//10*220))
    o.save('/tmp/'+PF+'minis.png');b.close()
'''
s=s.replace("eval(sys.argv[1])","[]").replace("COL=int(sys.argv[2]) if len(sys.argv)>2 else 4","")
exec(compile(s,'m','exec'))
