from glob import*
from bisect import*
f,=glob('/input/*')
_,*a=map(int,open(f).read().split())
r=''
while a:
 s=[]
 for x in a[1:a[0]+1]:j=bisect_left(s,x);s[j:j+1]=x,
 r+=f'{len(s)}\n';a=a[a[0]+1:]
open(f.replace('in','out'),'w').write(r)
