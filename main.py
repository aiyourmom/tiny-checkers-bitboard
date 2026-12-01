import json,os,urllib.request as R
M=100000;T={};KL={};H={};N=0;L=0;CT=0;CG=-1;MT=0;PS=0;NN=0;BT=[1<<i for i in range(64)]
F=(1<<64)-1;AF=0x0101010101010101;HF=0x8080808080808080;NA=F^AF;NH=F^HF
DR=[(7,NA),(9,NH),(-7,NH),(-9,NA)]
JM=[[] for _ in range(64)]
for s in range(64):
 r=s//8;f=s%8
 for k,dl in enumerate((7,9,-7,-9)):
  a=1 if k<2 else -1;b=-1 if k in(0,3) else 1
  if 0<=r+2*a<8 and 0<=f+2*b<8:JM[s].append(((r+a)*8+f+b,(r+2*a)*8+f+2*b,k))
PM=[0]*64;PK=[0]*64
for i in range(64):
 r=i//8;f=i%8;PM[i]=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0);PK[i]=3*(min(f,7-f)+min(r,7-r))-6
S64=[(i//4)*8+(i%4)*2+((i//4)&1) for i in range(32)]
B=W=G=0
def sh(x,s):return x<<s if s>0 else x>>-s
def D(s,g,p,d,o,w):
 global B,W,G
 f=0;E=W if w==0 else B;O=B|W
 for m,l,k in JM[s]:
  if k in d and E&BT[m] and not O&BT[l]:
   f=1;e=G&BT[m]
   if w==0:W^=BT[m];B^=BT[s]|BT[l]
   else:B^=BT[m];W^=BT[s]|BT[l]
   if e:G^=BT[m]
   if g:G^=BT[s]|BT[l]
   p.append(l)
   if not g and (l>=56 if w==0 else l<8):o.append(tuple(p))
   else:D(l,g,p,d,o,w)
   p.pop()
   if w==0:W^=BT[m];B^=BT[s]|BT[l]
   else:B^=BT[m];W^=BT[s]|BT[l]
   if e:G^=BT[m]
   if g:G^=BT[s]|BT[l]
 if not f and len(p)>1:o.append(tuple(p))
def moves(w):
 O=B|W;EM=F^O;own=B if w==0 else W;ok=own&G;en=W if w==0 else B;md=(0,1) if w==0 else (2,3);ld=[]
 for k,(s,mk) in enumerate(DR):
  P=own if k in md else ok;mid=sh(P&mk,s)&en
  if mid:
   land=sh(mid&mk,s)&EM
   if land:ld.append((land,s,P))
 if ld:
  cp=0
  for land,s,P in ld:cp|=sh(land,-2*s)&P
  o=[];q=cp
  while q:
   l=q&-q;a=l.bit_length()-1;q^=l;D(a,G&BT[a],[a],(0,1,2,3) if G&BT[a] else md,o,w)
  return o
 o=[]
 for k,(s,mk) in enumerate(DR):
  P=own if k in md else ok;tg=sh(P&mk,s)&EM
  while tg:
   l=tg&-tg;t=l.bit_length()-1;tg^=l;o.append((t-s,t))
 return o
def ap(mv,w):
 global B,W,G,MT,PS,NN
 f=mv[0];t=mv[-1];tk=0
 for a,c in zip(mv,mv[1:]):
  if abs(a//8-c//8)==2:tk|=BT[(a+c)//2]
 wk=G&BT[f];cr=0 if wk else (t>=56 if w==0 else t<8);tkk=tk&G;m0=MT;p0=PS;n0=NN
 if w==0:
  PS+=(PK[t] if wk or cr else PM[t])-(PK[f] if wk else PM[f])
  if cr:MT+=30
 else:
  PS-=((PK[t] if wk or cr else PM[63-t])-(PK[f] if wk else PM[63-f]))
  if cr:MT-=30
 q=tk
 while q:
  l=q&-q;m=l.bit_length()-1;q^=l;kg=G&BT[m]
  if w==0:MT+=130 if kg else 100;PS+=PK[m] if kg else PM[63-m]
  else:MT-=130 if kg else 100;PS-=PK[m] if kg else PM[m]
 NN-=tk.bit_count()
 if w==0:B^=BT[f]|BT[t];W&=~tk
 else:W^=BT[f]|BT[t];B&=~tk
 G&=~tk
 if wk:G^=BT[f]|BT[t]
 elif cr:G|=BT[t]
 return tk,tkk,wk,cr,m0,p0,n0
def un(mv,w,u):
 global B,W,G,MT,PS,NN
 tk,tkk,wk,cr,m0,p0,n0=u;f=mv[0];t=mv[-1];MT,PS,NN=m0,p0,n0
 if w==0:B^=BT[f]|BT[t];W|=tk
 else:W^=BT[f]|BT[t];B|=tk
 G|=tkk
 if wk:G^=BT[f]|BT[t]
 elif cr:G&=~BT[t]
def ev():return MT+PS+int(MT*(24-NN)/96)
class A(Exception):pass
def O(w,ms,tm,pl):
 return sorted(ms,key=lambda mv:-(100000*(mv==tm)+(1000*(len(mv)-1) if len(mv)>2 or abs(mv[0]//8-mv[1]//8)==2 else 0)+(500 if not (G&BT[mv[0]]) and (mv[-1]>=56 if w==0 else mv[-1]<8) else 0)+(400 if len(mv)==2 and mv in KL.get(pl,()) else 0)+H.get(mv,0)))
def rt(w,lg,q):
 global N
 if len(lg)==1:return lg[0]
 N=0;bv=lg[0];d=1
 try:
  while d<=20 and N<L:
   al=-M;bs=-M-1;bm=None
   for mv in O(w,lg,bv,0):
    u=ap(mv,w);q2=0 if abs(mv[0]//8-mv[1]//8)==2 else q+1
    try:sc=-nx(1-w,d-1,-M,-al,1,q2)
    finally:un(mv,w,u)
    if sc>bs:bs,bm=sc,mv
    al=max(al,sc)
   if bm:bv=bm
   d+=1
 except A:pass
 return bv
def nx(w,d,al,be,pl,q):
 global N
 N+=1
 if N>L:raise A()
 if q>=40:return CT if pl%2==0 else -CT
 ky=B+(W<<64)+(G<<128)+(w<<192)+(d<<193)+(q<<198);e=T.get(ky)
 if e:
  f0,s0,m0=e
  if f0==0 or f0==1 and s0>=be or f0==-1 and s0<=al:return s0-(pl if s0>90000 else -pl if s0<-90000 else 0)
 ms=moves(w)
 if not ms:return -M+pl
 cp=abs(ms[0][0]//8-ms[0][1]//8)==2
 if d<=0 and not cp:return ev() if w==0 else -ev()
 tm=e[2] if e else None;oa=al;bs=-M-1;bm=None
 for ix,mv in enumerate(O(w,ms,tm,pl)):
  u=ap(mv,w);q2=0 if abs(mv[0]//8-mv[1]//8)==2 else q+1
  try:
   if ix==0:sc=-nx(1-w,d-1,-be,-al,pl+1,q2)
   else:
    rd=d-2 if d>=3 and ix>=3 and abs(mv[0]//8-mv[1]//8)==1 else d-1
    sc=-nx(1-w,rd,-al-1,-al,pl+1,q2)
    if sc>al:sc=-nx(1-w,d-1,-be,-al,pl+1,q2)
  finally:un(mv,w,u)
  if sc>bs:bs,bm=sc,mv
  if sc>al:
   al=sc
   if al>=be:
    if abs(mv[0]//8-mv[1]//8)==1:
     k=KL.setdefault(pl,[])
     if mv not in k:k.insert(0,mv);del k[2:]
     H[mv]=H.get(mv,0)+d*d
    break
 if len(T)>200000:T.clear()
 T[ky]=(-1 if bs<=oa else 1 if bs>=be else 0,bs+(pl if bs>90000 else -pl if bs<-90000 else 0),bm)
 return bs
def parse(t):
 global B,W,G,MT,PS,NN
 s,sd,q=t.split();B=W=G=0;MT=PS=NN=0
 for i,c in enumerate(s):
  if c!='.':
   x=BT[S64[i]]
   if c=='b':B|=x;MT+=100;PS+=PM[S64[i]]
   elif c=='B':B|=x;G|=x;MT+=130;PS+=PK[S64[i]]
   elif c=='w':W|=x;MT-=100;PS-=PM[63-S64[i]]
   else:W|=x;G|=x;MT-=130;PS-=PK[S64[i]]
   NN+=1
 return 0 if sd=='b' else 1,int(q)
def nm(i):return 'abcdefgh'[i%8]+str(i//8+1)
NM={nm(S64[i]):S64[i] for i in range(32)}
def mt(mv):return ''.join(nm(x) for x in mv)
def post(u,p,y):
 with R.urlopen(u+p,json.dumps(y).encode(),timeout=30) as r:return json.load(r)
def bud(g):
 r=g.get('opponent_rating') or 0;return (4000,15000,30000)[(r>700)+(r>1100)]
def run():
 global L,CT,CG
 u=os.environ['MAKEFUN_ENV_URL']
 while True:
  g=post(u,'/game',{})
  if g.get('status')=='done':return
  n=g['game']
  if n!=CG:CG=n;T.clear();KL.clear();H.clear();CT=max(-25,min(25,((g.get('opponent_rating') or 0)-1050)//10))
  while g.get('status')=='your_move':
   w,q=parse(g['position'])
   lg=moves(w);el=g.get('legal_moves') or []
   if el and set(map(mt,lg))!=set(el):lg=[tuple(NM[t[i:i+2]] for i in range(0,len(t),2)) for t in el]
   L=bud(g)
   g=post(u,'/move',{'game':n,'move':mt(rt(w,lg,q))})
if __name__=='__main__':run()
