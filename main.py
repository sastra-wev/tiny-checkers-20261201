import os,json,urllib.request as R,urllib.error as E
S=bytearray(b"\xff"*128);J=bytearray(b"\xff"*128);MP=[0]*32;KP=[0]*32
AV=(0,0,3,6,10,15,21,0)
for x in range(32):
 r=x>>2;f=((x&3)<<1)|(r&1)
 for d in range(4):
  dr=1-d//2*2;df=d%2*2-1;r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   S[x*4+d]=r1*4+(f1>>1);r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:J[x*4+d]=r2*4+(f2>>1)
 v=AV[r]
 if 1<r<6 and 1<f<6:v+=4
 if f%7==0:v-=2
 if r==0:v+=(0,8,4,8)[f//2]
 MP[x]=v;KP[x]=6*(min(f,7-f)+min(r,7-r))-12
M=(1<<32)-1;MT=100000;NB=12000;TT={};HI={};ND=0;AB=0
D=lambda s,k:(0,1,2,3)if k else(0,1)if s==0 else(2,3)
def jmp(a,b,k,ds,o,t,s,tk,out):
 y=False
 for d in ds:
  l=J[b*4+d]
  if l==255 or o>>l&1:continue
  m=S[b*4+d]
  if not t>>m&1:continue
  y=True;n=tk|(1<<m)
  if not k and(l>=28 if s==0 else l<4):out.append(a|l<<5|n<<10|1<<42)
  else:jmp(a,l,k,ds,o&~(1<<m),t&~(1<<m),s,n,out)
 if not y and tk:out.append(a|b<<5|tk<<10)
def P(m):
 while m:
  b=m&-m;m^=b;yield b.bit_length()-1
def gen(B,W,K,s):
 u,t=(B,W)if s==0 else(W,B);o=u|t;out=[]
 for x in P(u):jmp(x,x,K>>x&1,D(s,K>>x&1),o&~(1<<x),t,s,0,out)
 if out:return out
 for x in P(u):
  k=K>>x&1
  for d in D(s,k):
   z=S[x*4+d]
   if z!=255 and not o>>z&1:out.append(x|z<<5|(1<<42 if not k and(z>=28 if s==0 else z<4)else 0))
 return out
def do(B,W,K,s,mv):
 f=mv&31;z=(mv>>5)&31;c=(mv>>10)&M;k=(K>>f)&1;K&=~(c|(1<<f))
 if k or mv>>42&1:K|=1<<z
 if s==0:B=(B&~(1<<f))|(1<<z);W&=~c
 else:W=(W&~(1<<f))|(1<<z);B&=~c
 return B,W,K
def ev(B,W,K,s):
 a=p=0
 for m,g in((B,1),(W,-1)):
  for x in P(m):
   y=x if g>0 else 31-x
   if K>>x&1:a+=300*g;p+=KP[y]*g
   else:a+=100*g;p+=MP[y]*g
 v=a+p+a*(24-(B|W).bit_count())//64
 return v if s==0 else-v
def neg(B,W,K,s,q,d,a,be,pl,lf):
 global ND,AB;ND+=1
 if ND>NB:AB=1;return 0
 if q>=40:return 0
 mv=gen(B,W,K,s)
 if not mv:return-MT+pl
 if pl>=lf:return 0
 if d<=0 and not(mv[0]>>10)&M:return ev(B,W,K,s)
 ky=B|(W<<32)|(K<<64)|(q<<96)|(s<<103);e=TT.get(ky);tm=0
 if e:
  ed,ef,es,tm=e
  if ed>=d:
   if ef==0:return es
   if ef==1 and es>=be:return es
   if ef==2 and es<=a:return es
 def kf(m):
  if m==tm:return 1<<60
  c=(m>>10)&M
  if c:return(1<<50)+100*c.bit_count()+200*(c&K).bit_count()
  return HI.get(m&1023,0)
 mv.sort(key=kf,reverse=True);bs=-MT-1;bm=mv[0];a0=a
 for m in mv:
  X,Y,Z=do(B,W,K,s,m)
  v=-neg(X,Y,Z,s^1,0 if(m>>10)&M else q+1,d-1,-be,-a,pl+1,lf)
  if AB:return 0
  if v>bs:bs=v;bm=m
  if v>a:
   a=v
   if a>=be:
    if not(m>>10)&M:HI[m&1023]=HI.get(m&1023,0)+d*d
    break
 if len(TT)>250000:TT.clear()
 TT[ky]=(d,2 if bs<=a0 else 1 if bs>=be else 0,bs,bm)
 return bs
def choose(B,W,K,s,q,lf):
 global ND,AB
 mv=gen(B,W,K,s)
 if len(mv)==1:return mv[0]
 ND=0;AB=0;bs=mv[0];od=mv
 for dp in range(1,80):
  a=-MT-1;cu={}
  for m in od:
   X,Y,Z=do(B,W,K,s,m)
   v=-neg(X,Y,Z,s^1,0 if(m>>10)&M else q+1,dp-1,-MT-1,-a,1,lf)
   if AB:break
   cu[m]=v
   if v>a:a=v
  if AB:break
  od.sort(key=lambda m:-cu.get(m,0));bs=od[0]
  if cu.get(bs,0)>MT-200:break
 return bs
def path(mv,lm):
 f=mv&31;z=(mv>>5)&31;c=(mv>>10)&M
 for t in lm:
  p=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1)for i in range(0,len(t),2)]
  if p[0]!=f or p[-1]!=z:continue
  cp=0
  for a,b in zip(p,p[1:]):
   if abs(a//4-b//4)==2:
    for d in range(4):
     if J[a*4+d]==b:cp|=1<<S[a*4+d]
  if cp==c:return t
 return lm[0]
def main():
 U=os.environ["MAKEFUN_ENV_URL"];op=R.build_opener(R.ProxyHandler({}))
 def post(p,b):
  rq=R.Request(U+p,data=json.dumps(b).encode())
  with op.open(rq,timeout=30)as r:return json.loads(r.read())
 while True:
  g=post("/game",{})
  if g.get("status")=="done":return
  while g.get("status")!="over":
   ps=g["position"].split();B=W=K=0
   for i,ch in enumerate(ps[0]):
    if ch.lower()=="b":B|=1<<i
    if ch.lower()=="w":W|=1<<i
    if ch.isupper():K|=1<<i
   s=ps[1]!="b";q=int(ps[2]);lf=g["max_plies"]-g["plies"];lm=g.get("legal_moves")or[]
   try:tx=path(choose(B,W,K,s,q,lf),lm)
   except Exception:tx=lm[0]if lm else""
   try:g=post("/move",{"game":g["game"],"move":tx})
   except E.HTTPError:g=post("/move",{"game":g["game"],"move":lm[0]})
main()
