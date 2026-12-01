import json,os,urllib.request as R
M=100000;T={};KL={};N=L=CT=MT=PS=NN=0;CG=-1;BT=[1<<i for i in range(64)]
F=(1<<64)-1;AF=0x0101010101010101;HF=0x8080808080808080
DR=[(7,~AF),(9,~HF),(-7,~HF),(-9,~AF)]
PM=[ord(c)-66 for c in'ABJBFBJAABBBBBBACDGGGGDCEFIIIIFEHILLLLIHLMPPPPMLQRRRRRRQABBBBBBA']
PK=[ord(c)-72 for c in'BEHKKHEBEHKNNKHEHKNQQNKHKNQTTQNKKNQTTQNKHKNQQNKHEHKNNKHEBEHKKHEB']
S64=[i//4*8+i%4*2+(i//4&1) for i in range(32)]
B=W=G=0
def V(s,k,w):return PK[s] if k else PM[s] if w==0 else PM[63-s]
def sh(x,s):return x<<s if s>0 else x>>-s
def J(w,s,m,l,e,g):
 global B,W,G
 a=BT[s]|BT[l];b=BT[m]
 if w==0:B^=a;W^=b
 else:W^=a;B^=b
 if e:G^=b
 if g:G^=a
def D(s,g,p,d,o,w):
 global B,W,G
 f=0
 for k,dd in enumerate((7,9,-7,-9)):
  m=s+dd;l=s+2*dd
  if k in d and 0<=l<64 and abs(l%8-s%8)==2 and (W,B)[w]&BT[m] and not (B|W)&BT[l]:
   f=1;e=G&BT[m];J(w,s,m,l,e,g)
   if not g and l//8==7-7*w:o.append(tuple(p+[l]))
   else:D(l,g,p+[l],d,o,w)
   J(w,s,m,l,e,g)
 if not f:o.append(tuple(p))
def moves(w):
 EM=F^B^W;own=(B,W)[w];ok=own&G;en=(W,B)[w];cp=0;qt=[]
 for k,(s,mk) in enumerate(DR):
  P=own if k//2==w else ok;aj=sh(P&mk,s);mid=aj&en
  if mid:
   land=sh(mid&mk,s)&EM
   if land:cp|=sh(land,-2*s)&P
  tg=aj&EM
  while tg:
   l=tg&-tg;t=l.bit_length()-1;tg^=l;qt.append((t-s,t))
 if cp:
  o=[];q=cp
  while q:
   l=q&-q;a=l.bit_length()-1;q^=l;g=G&BT[a];D(a,g,[a],(0,1,2,3) if g else ((0,1),(2,3))[w],o,w)
  return o,1
 return qt,0
def ap(mv,w):
 global B,W,G,MT,PS,NN
 s0=B,W,G,MT,PS,NN
 f=mv[0];t=mv[-1];tk=0
 for a,c in zip(mv,mv[1:]):
  if abs(a-c)in(14,18):tk|=BT[(a+c)//2]
 wk=G&BT[f];cr=0 if wk else t//8==7-7*w;sg=1-2*w;x=BT[f]|BT[t]
 PS+=sg*(V(t,wk or cr,w)-V(f,wk,w));MT+=30*sg*cr
 q=tk
 while q:
  l=q&-q;m=l.bit_length()-1;q^=l;kg=G&BT[m];MT+=(130 if kg else 100)*sg;PS+=sg*V(m,kg,1-w)
 NN-=tk.bit_count()
 if w==0:B^=x;W&=~tk
 else:W^=x;B&=~tk
 G&=~tk
 if wk:G^=x
 elif cr:G|=BT[t]
 return s0
def ev():return MT+PS+int(MT*(24-NN)/96)
class A(Exception):pass
def O(w,ms,tm,pl):
 return sorted(ms,key=lambda mv:-(100000*(mv==tm)+400*(mv==KL.get(pl))))
def rt(w,lg,q):
 global N
 if len(lg)==1:return lg[0]
 N=0;bv=lg[0];d=1
 try:
  while N<L:
   nx(w,d,-M,M,0,q);e=T.get((B,W,G,w,d,q))
   if e and e[2]:bv=e[2]
   d+=1
 except A:pass
 return bv
def nx(w,d,al,be,pl,q):
 global N,B,W,G,MT,PS,NN
 N+=1
 if N>L:raise A()
 if q>=40:return CT*(-1)**pl
 ky=(B,W,G,w,d,q);e=T.get(ky)
 if e:
  f0,s0,m0=e
  if f0==0 or f0>0 and s0>=be or f0<0 and s0<=al:return s0
 ms,cp=moves(w)
 if not ms:return -M+pl
 if d<=0 and not cp:return ev()*(1-2*w)
 tm=e[2] if e else None;oa=al;bs=-M-1;bm=None
 for ix,mv in enumerate(O(w,ms,tm,pl)):
  u=ap(mv,w);jp=abs(mv[0]//8-mv[1]//8);q2=0 if jp==2 else q+1
  try:
   rd=d-2 if d>=3 and ix>=3 and jp==1 else d-1
   sc=-nx(1-w,rd,-be,-al,pl+1,q2)
   if rd<d-1 and sc>al:sc=-nx(1-w,d-1,-be,-al,pl+1,q2)
  finally:B,W,G,MT,PS,NN=u
  if sc>bs:bs,bm=sc,mv
  if sc>al:
   al=sc
   if al>=be:
    if jp==1:KL[pl]=mv
    break
 T[ky]=(-1 if bs<=oa else 1 if bs>=be else 0,bs,bm)
 return bs
def parse(t):
 global B,W,G,MT,PS,NN
 s,sd,q=t.split();B=W=G=MT=PS=NN=0
 for i,c in enumerate(s):
  if c!='.':
   y=S64[i];x=BT[y];k=c<'a';v=130 if k else 100
   if c in'bB':B|=x;MT+=v;PS+=V(y,k,0)
   else:W|=x;MT-=v;PS-=V(y,k,1)
   if k:G|=x
   NN+=1
 return sd=='w',int(q)
def nm(i):return chr(97+i%8)+chr(49+i//8)
NM={nm(S64[i]):S64[i] for i in range(32)}
def mt(mv):return ''.join(nm(x) for x in mv)
def post(u,p,y):return json.loads(R.urlopen(u+p,json.dumps(y).encode()).read())
def run():
 global L,CT,CG
 u=os.environ['MAKEFUN_ENV_URL']
 while True:
  g=post(u,'/game',{})
  if g.get('status')=='done':return
  n=g['game']
  if n!=CG:
   CG=n;T.clear();KL.clear();r=g.get('opponent_rating')or 0;CT=25*(r>1150)-25*(r<900);L=(4000,16000,36000)[(r>700)+(r>1100)]
  while g.get('status')=='your_move':
   w,q=parse(g['position'])
   lg,_=moves(w);el=g.get('legal_moves') or []
   if el and set(map(mt,lg))!=set(el):lg=[tuple(NM[t[i:i+2]] for i in range(0,len(t),2)) for t in el]
   g=post(u,'/move',{'game':n,'move':mt(rt(w,lg,q))})
if __name__=='__main__':run()
