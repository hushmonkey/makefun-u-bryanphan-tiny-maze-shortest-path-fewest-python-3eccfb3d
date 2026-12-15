import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if'.in'in f:
  a=open(I+'/'+f).read().split()
  t=int(a[0]);p=1;o=[]
  for _ in[0]*t:
   R=int(a[p]);C=int(a[p+1]);p+=2
   g=''.join(a[p:p+R]);p+=R
   s=g.index('S');e=g.index('E')
   q=[s];v={s};d=0
   while q:
    n=[]
    for x in q:
     if x==e:o+=str(d),;q=n=[];break
     for y in(x+C,x-C,x+1,x-1):
      if 0<=y<len(g)and g[y]!='#'and(x%C and y==x-1 or y==x+1 and(x+1)%C or y==x+C or y==x-C):
       if y not in v:v.add(y);n+=[y]
    if not q:break
    q=n;d+=1
   else:o+='-1',
  open(O+'/'+f.replace('.in','.out'),'w').write('\n'.join(o)+'\n')
