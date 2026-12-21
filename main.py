import os,re
f=os.listdir('/input')[0]
open('/output/'+f[:-3]+'.out','w').write(str(sum(int(x)for x in re.findall(r'took=(\d{1,30})ms',open('/input/'+f).read()))))