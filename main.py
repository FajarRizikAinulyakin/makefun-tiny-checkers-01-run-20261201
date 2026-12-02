import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
B=10000
D=0xAA55AA55AA55AA55
A=0x0101010101010101
C=0x0202020202020202
G=0x4040404040404040
H=0x8080808080808080
T=0xFF00000000000000
L="abcdefgh"
TT={}
ND=[0]
class X(Exception):pass
R=bytes(int(f"{i:08b}"[::-1],2)for i in range(256))
def F(x):return int.from_bytes(x.to_bytes(8,"little").translate(R)[::-1],"little")
MD=((7,~(A|C)),(9,~(G|H)))
KD=MD+((-7,~(G|H)),(-9,~(A|C)))
def J(c,om,ok,em,ek,ep,k,s,p,cp,o):
 f=0
 for d,m in(KD if k else MD):
  if c&m:
   v=(c<<d) if d>0 else(c>>-d)
   l=(v<<d) if d>0 else(v>>-d)
   if(v&(em|ek))and(l&ep):
    f=1
    if(not k)and(l&T):o.append((s,l,cp|v,1,p+(l.bit_length()-1,),1050+100*(cp|v).bit_count()))
    else:J(l,om,ok,em&~v,ek&~v,(ep|c|v)&~l,k,s,p+(l.bit_length()-1,),cp|v,o)
 if not f and len(p)>1:o.append((s,c,cp,0,p,1000+100*cp.bit_count()))
def g(om,ok,em,ek):
 ep=D&~(om|ok|em|ek);o=[];p=om|ok
 while p:
  b=p&-p;p^=b
  J(b,om&~b,ok&~b,em,ek,ep|b,b&ok,b,(b.bit_length()-1,),0,o)
 if o:return o
 for d,m in((7,~A),(9,~H)):
  q=((om&m)<<d)&ep
  while q:
   t=q&-q;q^=t;f=t>>d;fq=f.bit_length()-1;tq=t.bit_length()-1
   o.append((f,t,0,1 if t&T else 0,(fq,tq),54 if t&T else 4+(2 if 2<=(tq&7)<=5 else 0)-(2 if 2<=(fq&7)<=5 else 0)))
 for d,m in((7,~A),(9,~H),(-7,~H),(-9,~A)):
  q=(((ok&m)<<d) if d>0 else((ok&m)>>-d))&ep
  while q:
   t=q&-q;q^=t;f=(t>>d) if d>0 else(t<<-d);fq=f.bit_length()-1;tq=t.bit_length()-1
   o.append((f,t,0,0,(fq,tq),abs((fq&7)-3)+abs((fq>>3)-3)-abs((tq&7)-3)-abs((tq>>3)-3)))
 return o
def e(om,ok,em,ek):
 s=0;x=om
 while x:
  b=x&-x;x^=b;q=b.bit_length()-1;r=q>>3
  s+=100+r*4+(6 if r==0 else 0)+(2 if 2<=(q&7)<=5 else 0)
 x=em
 while x:
  b=x&-x;x^=b;q=(b.bit_length()-1)^63;r=q>>3
  s-=100+r*4+(6 if r==0 else 0)+(2 if 2<=(q&7)<=5 else 0)
 x=ok
 while x:
  b=x&-x;x^=b;q=b.bit_length()-1
  s+=175+5-abs((q&7)-3)-abs((q>>3)-3)
 x=ek
 while x:
  b=x&-x;x^=b;q=(b.bit_length()-1)^63
  s-=175+5-abs((q&7)-3)-abs((q>>3)-3)
 n=(om|ok|em|ek).bit_count()
 return s+s*(24-n)//32
def y(om,ok,em,ek,m):
 f,t,cp,cr=m[0],m[1],m[2],m[3]
 if f&ok:nk=(ok^f)|t;nm=om
 elif cr:nm=om^f;nk=ok|t
 else:nm=(om^f)|t;nk=ok
 return F(em&~cp),F(ek&~cp),F(nm),F(nk)
def S(om,ok,em,ek,dp,a,b,nc,pl):
 ND[0]+=1
 if ND[0]>B:raise X
 if nc>=40:return 0,None
 mv=g(om,ok,em,ek)
 if not mv:return-100000+pl,None
 if dp<=0 and not mv[0][2]:return e(om,ok,em,ek),None
 k=(om,ok,em,ek,nc);t=TT.get(k)
 if t and t[0]>=dp:
  sc,fl,bm=t[1],t[2],t[3]
  if fl==0:return sc,bm
  if fl==1 and sc>=b:return sc,bm
  if fl==2 and sc<=a:return sc,bm
 mv.sort(key=lambda m:m[5],reverse=True)
 if t and t[3] in mv:mv.remove(t[3]);mv.insert(0,t[3])
 a0=a;be=-1000000;bm=mv[0]
 for m in mv:
  nm,nk,n2,k2=y(om,ok,em,ek,m)
  s,_=S(nm,nk,n2,k2,dp-1 if not m[2] else dp,-b,-a,0 if m[2] else nc+1,pl+1)
  s=-s
  if s>be:be=s;bm=m
  if be>a:a=be
  if a>=b:break
 fl=0 if be>a0 and be<b else(1 if be>=b else 2)
 TT[k]=(dp,be,fl,bm)
 return be,bm
def K(om,ok,em,ek,nc):
 mv=g(om,ok,em,ek)
 if not mv:return None
 if len(mv)==1:return mv[0]
 ND[0]=0
 if len(TT)>300000:TT.clear()
 be=mv[0]
 for d in range(1,40):
  try:s,m=S(om,ok,em,ek,d,-1000000,1000000,nc,0)
  except X:break
  be=m
  if s>90000:break
 return be
def P(p,bo):
 q=u.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
def Q(po):
 f=po.split();s=f[0];bm=bk=wm=wk=0
 for i,ch in enumerate(s):
  if ch==".":continue
  r=i//4;fl=(i%4)*2+(r&1);bt=1<<(r*8+fl)
  if ch=="b":bm|=bt
  elif ch=="B":bk|=bt
  elif ch=="w":wm|=bt
  else:wk|=bt
 if f[1]=="w":return F(wm),F(wk),F(bm),F(bk),int(f[2]),63
 return bm,bk,wm,wk,int(f[2]),0
while True:
 z=P("/game",{})
 if z["status"]=="done":break
 while z["status"]=="your_move":
  om,ok,em,ek,nc,fl=Q(z["position"])
  m=K(om,ok,em,ek,nc)
  mv=z["legal_moves"][0] if m is None else"".join(L[(sq^fl)&7]+str(((sq^fl)>>3)+1)for sq in m[4])
  if mv not in z["legal_moves"]:mv=z["legal_moves"][0]
  z=P("/move",{"game":z["game"],"move":mv})
