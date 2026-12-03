import os,json,urllib.request as U
RF=[(x>>2,((x&3)<<1)|(x>>2&1)) for x in range(32)]
S=[-1]*128;J=[-1]*128
VM=[];VK=[]
for x in range(32):
 r,f=RF[x]
 VM.append(100+(0,0,3,6,10,15,22,0)[r]+4*(5>=r>=2 and 5>=f>=2)-2*(f%7==0)+10*(r==0))
 VK.append(200+(min(r,7-r)+min(f,7-f))*3-6)
 for d in range(4):
  a,b=r+(1,-1)[d>>1],f+(-1,1)[d&1]
  if 0<=a<8 and 0<=b<8:
   S[x*4+d]=a*4+(b>>1)
   a,b=a+(1,-1)[d>>1],b+(-1,1)[d&1]
   if 0<=a<8 and 0<=b<8:J[x*4+d]=a*4+(b>>1)
DR=[(0,1),(2,3)]
def bits(x):
 while x:yield (x&-x).bit_length()-1;x&=x-1
def parse(t):
 p=t.split();z=[0,0,0,0]
 for i,c in enumerate(p[0]):
  if c!='.':z["bBwW".index(c)]|=1<<i
 return *z,0 if p[1]=='b' else 1,int(p[2])
def jg(sq,kg,m,k,em,ek,s,cap,vv,frm,out):
 n0=len(out);occ=m|k|em|ek
 for d in (0,1,2,3) if kg else DR[s]:
  i=sq*4+d;md=S[i];ld=J[i]
  if ld<0 or occ>>ld&1:continue
  mb=1<<md
  if em&mb:nem,nek,nv=em&~mb,ek,vv+1
  elif ek&mb:nem,nek,nv=em,ek&~mb,vv+3
  else:continue
  if not kg and (ld>=28 if s==0 else ld<4):
   out.append((m,k|(1<<ld),nem,nek,cap|mb,nv,frm,ld))
  else:jg(ld,kg,m,k,nem,nek,s,cap|mb,nv,frm,out)
 if len(out)==n0 and cap:
  a,b=m if kg else m|(1<<sq),k|(1<<sq) if kg else k
  out.append((a,b,em,ek,cap,vv,frm,sq))
def gen(bm,bk,wm,wk,s):
 m,k,fm,fk=(wm,wk,bm,bk) if s else (bm,bk,wm,wk)
 out=[];occ=m|k|fm|fk;res=[]
 for sq in bits(m|k):
  b=1<<sq;kg=1 if k&b else 0
  jg(sq,kg,m&~b,k&~b,fm,fk,s,0,0,sq,out)
  if not out:
   for d in (0,1,2,3) if kg else DR[s]:
    to=S[sq*4+d]
    if to<0 or occ>>to&1:continue
    if kg:nm,nk=m,(k&~b)|(1<<to)
    elif to>=28 if s==0 else to<4:nm,nk=m&~b,k|(1<<to)
    else:nm,nk=(m&~b)|(1<<to),k
    res.append((fm,fk,nm,nk,0,0,sq,to) if s else (nm,nk,fm,fk,0,0,sq,to))
 if out and s:out=[(c,d,a,b,cp,vv,fr,to) for a,b,c,d,cp,vv,fr,to in out]
 return out if out else res
def ev(bm,bk,wm,wk,s):
 t=0
 for x,tb,sg,mr in ((bm,VM,1,0),(bk,VK,1,0),(wm,VM,-1,1),(wk,VK,-1,1)):
  for i in bits(x):t+=sg*tb[31-i if mr else i]
 mb,mw,kb,kw=bm.bit_count(),wm.bit_count(),bk.bit_count(),wk.bit_count()
 mt=100*(mb-mw)+200*(kb-kw)
 t+=mt*(24-mb-mw-kb-kw)//48
 return t if s==0 else -t
TT={};ND=[0];CU=[0];NB=[0]
def sr(bm,bk,wm,wk,s,q,d,a,be):
 ND[0]+=1
 if ND[0]>NB[0]+8e3:raise Exception
 if q>=40:return 0
 key=(bm,bk,wm,wk,s);tm=None
 if d>0:
  e=TT.get(key)
  if e:
   tm=e[3]
   if e[0]>=d:
    v,f=e[1],e[2]
    if f==0:return v
    if f==1:a=max(a,v)
    else:be=min(be,v)
    if a>=be:return v
 ms=gen(bm,bk,wm,wk,s)
 if not ms:return -10**5
 if d<=0 and not ms[0][4]:return ev(bm,bk,wm,wk,s)
 ms.sort(key=lambda mv:(10**8 if (mv[6],mv[7],mv[4])==tm else 0)+(mv[5] if mv[4] else 0),reverse=True)
 bst=-10**9;bmv=None;a0=a
 for mv in ms:
  sc=-sr(*mv[:4],1-s,0 if mv[4] else q+1,max(d-1,0),-be,-a)
  if sc>bst:bst=sc;bmv=(mv[6],mv[7],mv[4])
  if sc>a:
   a=sc
   if a>=be:break
 if d>0:
  if len(TT)>40e4:TT.clear()
  TT[key]=(d,bst,1 if bst>=be else 2 if bst<=a0 else 0,bmv)
 return bst
def pick(bm,bk,wm,wk,s,q,L):
 ms=gen(bm,bk,wm,wk,s);mp={}
 for t in L:
  idx=[(ord(t[i+1])-49)*4+((ord(t[i])-97)>>1) for i in range(0,len(t),2)]
  cp=0
  for x,y in zip(idx,idx[1:]):
   r1,r2=RF[x][0],RF[y][0]
   if abs(r2-r1)==2:cp|=1<<S[x*4+(0 if r2>r1 else 2)+(1 if RF[y][1]>RF[x][1] else 0)]
  mp[(idx[0],idx[-1],cp)]=t
 ND[0]=0;d=0;NB[0]=(12000,7000,4000)[(CU[0]>=6e6)+(CU[0]>=9e6)]
 while d<64:
  d+=1;a=-10**9;cb=ms[0]
  try:
   for mv in ms:
    sc=-sr(*mv[:4],1-s,0 if mv[4] else q+1,d-1,-10**9,-a)
    if sc>a:a=sc;cb=mv
  except Exception:pass
  bst=cb;ms.remove(cb);ms.insert(0,cb)
  if ND[0]>NB[0]:break
 CU[0]+=ND[0]
 return mp.get((bst[6],bst[7],bst[4]),L[0])
if __name__=="__main__":
 E=os.getenv("MAKEFUN_ENV_URL")
 def post(p,o):
  return json.loads(U.urlopen(U.Request(E+p,data=json.dumps(o).encode())).read())
 g=post("/game",{})
 while g["status"]!="done":
  if g["status"]=="over":g=post("/game",{});continue
  L=g["legal_moves"]
  try:
   bm,bk,wm,wk,s,q=parse(g["position"]);mv=pick(bm,bk,wm,wk,s,q,L)
  except Exception:mv=L[0]
  try:g=post("/move",{"game":g["game"],"move":mv})
  except Exception:g=post("/move",{"game":g["game"],"move":L[0]})
