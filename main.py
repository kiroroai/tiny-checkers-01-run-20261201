import json,os,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
ST=[[-1]*4 for _ in range(32)];JP=[x[:]for x in ST];PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);v=(0,0,2,4,7,11,16,0)[r]
 if 1<r<6 and 1<f<6:v+=3
 if f%7==0:v-=1
 if r==0:v+=(0,0,8,0,4,0,8,0)[f]
 PM[s]=v;PK[s]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:ST[s][d]=x*4+(y>>1)
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:JP[s][d]=x*4+(y>>1)
DR=(((0,1),(2,3)),((0,1,2,3),)*2)
TT={};HI=[0]*2048;ND=0;BG=9000
mj=lambda v,p:v-p if v>99900 else v+p if v<-99900 else v
class A(Exception):...
def jp(s,k,oc,th,tk,ph,ms,sd):
 a=0
 for d in DR[k][sd]:
  l=JP[s][d]
  if l<0 or oc>>l&1:continue
  md=ST[s][d];w=1<<md
  if not th>>md&1:continue
  a=1;t=tk|w
  if not k and l>>2==7-7*sd:ms.append((ph[0],l,t,1,ph+(l,)))
  else:jp(l,k,oc&~w,th&~w,t,ph+(l,),ms,sd)
 if not a and tk:ms.append((ph[0],s,tk,0,ph))
def gen(bm,bk,wm,wk,sd):
 us=bm|bk if sd==0 else wm|wk;th=wm|wk if sd==0 else bm|bk;kg=bk if sd==0 else wk
 oc=us|th;ms=[];qs=[];m=us
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=kg>>s&1;jp(s,k,oc&~b,th,0,(s,),ms,sd)
  for d in DR[k][sd]:
   t=ST[s][d]
   if t>=0 and not oc>>t&1:qs.append((s,t,0,1 if not k and t>>2==7-7*sd else 0,(s,t)))
 return ms or qs
def ap(bm,bk,wm,wk,sd,mv):
 f,t,tk,cr,_=mv
 if sd==0:
  k=bk>>f&1
  return bm&~(1<<f)|(0 if k or cr else 1<<t),bk&~(1<<f)|(1<<t if k or cr else 0),wm&~tk,wk&~tk
 k=wk>>f&1
 return bm&~tk,bk&~tk,wm&~(1<<f)|(0 if k or cr else 1<<t),wk&~(1<<f)|(1<<t if k or cr else 0)
def ev(bm,bk,wm,wk,sd):
 a=p=n=0
 for m,v,t,g in((bm,100,PM,1),(bk,280,PK,1),(wm,100,PM,-1),(wk,280,PK,-1)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b
   x=q if g>0 else 31-q;a+=g*v;p+=g*t[x];n+=1
 s=a+p+a*(24-n)//96
 return s*(1-2*sd)
def sr(bm,bk,wm,wk,sd,dp,al,be,pl,q):
 global ND
 ND+=1
 if ND>BG:raise A
 if q>=40:return 0
 K=(bm,bk,wm,wk,sd,q)
 e=TT.get(K);tm=None
 if e and e[0]>=dp:
  _,f,v,tm=e
  s=mj(v,pl)
  if f==1:al=max(al,s)
  elif f==0:return s
  else:be=min(be,s)
  if al>=be:return s
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -100000+pl
 cp=[m for m in ms if m[2]]
 if dp<=0 and not cp:return ev(bm,bk,wm,wk,sd)
 us=cp if dp<=0 else ms
 ok=wk if sd==0 else bk
 def ky(mv):
  v=HI[sd<<10|mv[0]<<5|mv[1]]
  if mv[2]:v+=1000+100*mv[2].bit_count()+180*(mv[2]&ok).bit_count()
  if mv[3]:v+=500
  if mv==tm:v+=100000
  return -v
 us.sort(key=ky)
 a0=al;b0=be;best=-1<<20;bmv=us[0]
 for mv in us:
  nb=ap(bm,bk,wm,wk,sd,mv)
  sc=-sr(*nb,1-sd,dp-1,-be,-al,pl+1,0 if mv[2] else q+1)
  if sc>best:best=sc;bmv=mv
  if best>al:al=best
  if al>=be:break
 if al>=be and not bmv[2]:
  HI[sd<<10|bmv[0]<<5|bmv[1]]+=dp*dp
 TT[K]=(dp,(best>=b0)-(best<=a0),mj(best,-pl),bmv)
 return best
def rt(bm,bk,wm,wk,sd,q):
 global ND
 ms=gen(bm,bk,wm,wk,sd)
 if len(ms)==1:return ms[0]
 om=ms;bs=None
 for dp in range(1,17):
  ND=0
  try:
   W=lambda a,b:-sr(*nb,1-sd,dp-1,a,b,1,0 if mv[2] else q+1)
   sc=[];al=-1<<20
   for mv in om:
    nb=ap(bm,bk,wm,wk,sd,mv)
    s=W(-1<<20,1<<20)if not sc else W(-al-1,-al)
    if sc and s>al:s=W(-1<<20,-al)
    sc.append((s,mv));al=max(al,s)
   sc.sort(reverse=True)
   bs=sc[0][1];om=[m for _,m in sc]
  except A:
   if sc:bs=max(sc)[1]
   break
 return bs or ms[0]
def post(p,b):
 try:
  with u.urlopen(u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})) as x:return json.load(x)
 except Exception as e:exit(e)
def ps(p):
 f,sd,q=p.split();z=[0]*4
 for i,c in enumerate(f):
  if c!='.':z["bBwW".index(c)]|=1<<i
 return z[0],z[1],z[2],z[3],sd=='w',int(q)
def ch(bm,bk,wm,wk,sd,q,lg):
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return lg[0]
 mv=ms[0] if len(ms)==1 else rt(bm,bk,wm,wk,sd,q)
 s=''.join("abcdefgh"[(x&3)*2+((x>>2)&1)]+str((x>>2)+1)for x in mv[4])
 return s if s in lg else lg[0]
while 1:
 g=post("/game",{});TT.clear()
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,sd,q=ps(g["position"])
  g=post("/move",{"game":g["game"],"move":ch(bm,bk,wm,wk,sd,q,g["legal_moves"])})
