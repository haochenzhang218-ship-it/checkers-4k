import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 q=urllib.request.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit("env "+str(e))
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2=r+dr;f2=f+df;j=-1;k=-1
  if 0<=r2<8 and 0<=f2<8:
   j=r2*4+(f2-(r2&1))//2;r3=r+2*dr;f3=f+2*df
   if 0<=r3<8 and 0<=f3<8:k=r3*4+(f3-(r3&1))//2
  t.append((j,k))
 NB.append(tuple(t))
PM=[0]*32;PK=[0]*32
AD=[0,0,2,4,7,11,16,0]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 PM[i]=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 PK[i]=3*(min(f,7-f)+min(r,7-r))-6
MATE=900000
TT={};KIL={}
NOD=[0];LIM=[0]
DS=[0,(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
class Ab(Exception):pass
def jmp(B,s,i,p,pa,ca,out):
 f=0
 for d in DS[p]:
  j,k=NB[i][d]
  if j<0 or k<0:continue
  q=B[j]
  if q and(q<=2)!=(s==0) and B[k]==0:
   if(p==1 and k>=28)or(p==3 and k<4):
    out.append((pa+(k,),ca+(j,)));f=1;continue
   B[i]=0;B[j]=0;B[k]=p
   jmp(B,s,k,p,pa+(k,),ca+(j,),out)
   B[k]=0;B[j]=q;B[i]=p;f=1
 if not f and ca:out.append((pa,ca))
def gen(B,s):
 cp=[];st=[]
 for i,p in enumerate(B):
  if p==0 or(p<=2)!=(s==0):continue
  o=[];jmp(B,s,i,p,(i,),(),o);cp+=o
  for d in DS[p]:
   j,k=NB[i][d]
   if j>=0 and B[j]==0:st.append(((i,j),()))
 return cp,st
def mk(B,mv):
 pa,ca=mv;p=B[pa[0]];B[pa[0]]=0;cp=[]
 for c in ca:cp.append(B[c]);B[c]=0
 q=2 if p==1 and pa[-1]>=28 else 4 if p==3 and pa[-1]<4 else p
 B[pa[-1]]=q
 return(p,tuple(cp),q)
def un(B,mv,u):
 pa,ca=mv;p,cp,q=u;B[pa[-1]]=0
 for c,v in zip(ca,cp):B[c]=v
 B[pa[0]]=p
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p==1:t+=100+PM[i]
  elif p==2:t+=175+PK[i]
  elif p==3:t-=100+PM[31-i]
  elif p==4:t-=175+PK[31-i]
 return t if s==0 else -t
def qs(B,a,b,s,nc,ply):
 NOD[0]+=1
 if NOD[0]>LIM[0]:raise Ab
 if nc>=40:return 0
 cp,st=gen(B,s)
 if not cp and not st:return-MATE+ply
 if not cp:return ev(B,s)
 cp.sort(key=lambda m:-sum(175-75*(B[c]&1)for c in m[1]))
 best=-MATE
 for mv in cp:
  u=mk(B,mv);v=-qs(B,-b,-a,1-s,0,ply+1);un(B,mv,u)
  if v>best:best=v
  if best>a:a=best
  if a>=b:break
 return best
def srch(B,d,a,b,s,nc,ply):
 NOD[0]+=1
 if NOD[0]>LIM[0]:raise Ab
 if nc>=40:return 0
 key=(bytes(B),s)
 e=TT.get(key)
 if e and e[0]>=d:
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:return qs(B,a,b,s,nc,ply)
 cp,st=gen(B,s)
 ms=cp if cp else st
 if not ms:return-MATE+ply
 tm=e[3]if e else None
 ms.sort(key=lambda m:(-10000 if m==tm else 0)+(-sum(175-75*(B[c]&1)for c in m[1])if m[1] else 0)+KIL.get((ply,m[0][0],m[0][-1]),0))
 best=-MATE;bm=None;fl=2
 for mv in ms:
  u=mk(B,mv);v=-srch(B,d-1,-b,-a,1-s,0 if mv[1] else nc+1,ply+1);un(B,mv,u)
  if v>best:best=v;bm=mv
  if best>a:a=best
  if a>=b:
   fl=1
   if not mv[1]:KIL[(ply,mv[0][0],mv[0][-1])]=1000
   break
 if len(TT)>4e5:TT.clear()
 TT[key]=(d,fl,best,bm)
 return best
def parse(s):
 a=s.split()
 return[".bBwW".index(c)for c in a[0]],0 if a[1]=='b' else 1,int(a[2])
def mstr(mv):
 return"".join("abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)for i in mv[0])
def choose(B,s,nc,legal):
 cp,st=gen(B,s)
 ms=cp if cp else st
 if len(ms)==1:return mstr(ms[0])
 n=sum(1 for p in B if p)
 LIM[0]=24000 if n<=8 else 26000 if n<=14 else 28000
 best=ms[0];bv=-MATE
 ms.sort(key=lambda m:-sum(175-75*(B[c]&1)for c in m[1]))
 NOD[0]=0
 for d in range(1,14):
  try:
   a=-MATE;bv=-MATE;bm=None
   for mv in ms:
    u=mk(B,mv);v=-srch(B,d-1,-MATE,-a,1-s,0 if mv[1] else nc+1,1);un(B,mv,u)
    if v>bv:bv=v;bm=mv
    if v>a:a=v
   best=bm
   if bv>=MATE-100:break
  except Ab:break
 return mstr(best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,s,nc=parse(g["position"])
  mv=choose(B,s,nc,g["legal_moves"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
