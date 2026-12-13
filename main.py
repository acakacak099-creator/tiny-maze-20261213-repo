from os import getenv,listdir
I=getenv('MAKEFUN_INPUT_DIR','/input');O=getenv('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(I)[0];L=open(I+'/'+f).read().split()
o=[]
i=1
for _ in range(int(L[0])):
 R,C=int(L[i]),int(L[i+1]);s='#'.join(L[i+2:i+R+2]);i+=R+2;C+=1
 a=s.index('S');e=s.index('E');d={a:0};q=[a]
 for x in q:
  for y in x-1,x+1,x-C,x+C:
   if 0<=y<len(s)and s[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=str(d.get(e,-1)),
open(O+'/'+f[:-3]+'.out','w').write('\n'.join(o))
