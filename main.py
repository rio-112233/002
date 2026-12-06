import os,sys,json,urllib.request,time as T
def S(r,c):return r*4+c//2 if 0<=r<8 and 0<=c<8 and(r+c)%2 else -1
def R(i):
 r=i//4;return r,2*(i%4)+(1 if r%2==0 else 0)
def Q(i):
 r,c=R(i);return chr(97+c)+str(8-r)
def P(s):return S(8-int(s[1]),ord(s[0])-97)
def F(p):return ''.join(Q(i) for i in p)
def J(b,s,p,q,c,o):
 r,a=R(p);v=b[p];k=abs(v)==2;f=0
 for d,e in [(-1,-1),(-1,1),(1,-1),(1,1)] if k else ([(-1,-1),(-1,1)] if v>0 else [(1,-1),(1,1)]):
  j=S(r+d,a+e);l=S(r+2*d,a+2*e)
  if j>=0 and l>=0 and b[j] and b[j]*v<0 and not b[l] and j not in c:
   f=1;n=list(b);n[j]=0;n[p]=0;n[l]=v
   if(v>0 and r+2*d==0)or(v<0 and r+2*d==7):o.append(q+[l])
   else:J(n,s,l,q+[l],c+[j],o)
 if not f and len(q)>1:o.append(q)
def M(b,s):
 Jx=[]
 for i,v in enumerate(b):
  if v*s>0:J(b,s,i,[i],[],Jx)
 if Jx:return Jx
 O=[]
 for i,v in enumerate(b):
  if v*s>0:
   r,a=R(i);k=abs(v)==2
   for d,e in [(-1,-1),(-1,1),(1,-1),(1,1)] if k else ([(-1,-1),(-1,1)] if v>0 else [(1,-1),(1,1)]):
    j=S(r+d,a+e)
    if j>=0 and not b[j]:O.append([i,j])
 return O
def A(b,p):
 n=list(b);v=n[p[0]];n[p[0]]=0
 for x,y in zip(p,p[1:]):
  r1,c1=R(x);r2,c2=R(y)
  if abs(r2-r1)==2:n[S((r1+r2)//2,(c1+c2)//2)]=0
 n[p[-1]]=2*(1 if v>0 else -1) if(v>0 and R(p[-1])[0]==0)or(v<0 and R(p[-1])[0]==7) else v
 return tuple(n)
def E(b):
 t=0
 for i,v in enumerate(b):
  if v:
   r,c=R(i);a=abs(v);w=300 if a==2 else 100+((7-r)*4 if v>0 else r*4)+(6 if 2<=r<=5 and 2<=c<=5 else 0)+(4 if a==1 and((v>0 and r==7)or(v<0 and r==0))else 0)
   t+=w if v>0 else -w
 return t
D={};N=[0]
def G(b,s,d,a,e,pl):
 N[0]+=1
 if N[0]>12000:raise StopIteration
 if d==0:
  z=E(b)*s
  if z>=e:return e
  for p in M(b,s):
   if len(p)>2:
    z=max(z,-G(A(b,p),-s,0,-e,-a,pl+1))
    if z>=e:break
  return z
 k=(b,s,d)
 if k in D:return D[k]
 m=M(b,s)
 if not m:return -10000+pl
 m.sort(key=lambda p:(-len(p),p));x=-10**9
 for p in m:
  try:y=-G(A(b,p),-s,d-1,-e,-a,pl+1)
  except StopIteration:break
  x=max(x,y);a=max(a,y)
  if a>=e:break
 D[k]=x;return x
def B(b,s):
 global D;D={};N[0]=0;z=-10**9;q=None;m=M(b,s)
 if not m:return None
 m.sort(key=lambda p:(-len(p),p))
 for d in (2,4,6,8,10):
  N[0]=0
  try:
   for p in m:
    y=-G(A(b,p),-s,d-1,-10**9,10**9,1)
    if y>z:z,q=y,p
  except StopIteration:break
  if N[0]>=12000:break
 return q
def H(u,d=None):
 q=urllib.request.Request(u,data=json.dumps(d).encode() if d is not None else None,headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=10) as r:return json.loads(r.read() or b'{}')
def W(x):
 if isinstance(x,dict):
  for k in ('board','position','squares','state'):
   if k in x:return W(x[k])
  return None
 if isinstance(x,str) and len(x)>=32:
  m={'w':1,'W':2,'b':-1,'B':-2,'.':0,'0':0};return tuple(m.get(c,0) for c in x[:32])
 if isinstance(x,list):
  if len(x)==32:return tuple(map(int,x))
  if len(x)==64:return tuple(int(x[r*8+c]) for r in range(8) for c in range(8) if(r+c)%2)
def main():
 if '--version' in sys.argv:print('tiny-checkers 1.1');return
 u=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
 if u:
  try:d=H(u)
  except Exception:d={}
  b=W(d);me=str(d.get('you')or d.get('side')or 'white');s=1 if me[0] in 'wW' else -1
  if b is not None:
   while True:
    t=str(d.get('turn')or d.get('to_move')or me)
    if d.get('game_over')or d.get('winner'):break
    if t[0] not in (me[0],'w' if s>0 else 'b'):
     T.sleep(.5)
     try:d=H(u)
     except Exception:break
     b=W(d)or b;continue
    p=B(b,s)
    if not p:break
    try:d=H(u+'/move',{'move':F(p)})
    except Exception:
     try:d=H(u,{'move':F(p)})
     except Exception:break
    b=W(d)or b
   return
 d=sys.stdin.read().strip()
 if d:
  b=W(d)
  if b is not None:
   p=B(b,1);print(F(p) if p else 'resign');return
 b=tuple([-1]*12+[0]*8+[1]*12);print(F(B(b,1)))
if __name__=='__main__':main()
