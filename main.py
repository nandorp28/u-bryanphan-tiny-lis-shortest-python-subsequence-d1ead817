import os,bisect
I=os.environ['MAKEFUN_INPUT_DIR'];O=os.environ['MAKEFUN_OUTPUT_DIR'];f=os.listdir(I)[0]
d=[*map(int,open(I+'/'+f).read().split())];p=1;r=''
while d[0]:
 d[0]-=1;s=[]
 for x in d[p+1:][:d[p]]:j=bisect.bisect_left(s,x);s[j:j+1]=[x]
 p+=d[p]+1;r+=f'{len(s)}\n'
open(O+'/'+f[:-2]+'out','w').write(r)