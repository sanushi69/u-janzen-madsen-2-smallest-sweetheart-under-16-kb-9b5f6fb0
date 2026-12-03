import json,os,re
W=re.compile(r'[^\W_]+').findall
L=lambda s:[x.lower() for x in W(s)]
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
s={x for x in L(d['message']) if len(x)>2}
u=[h[6:] for h in d['history'] if h[1]=='s']
p=[h[11:] for h in d['history'] if h[1]=='o']
n=[]
for h in u:
 if any(x.lower() in s for x in W(h)):
  for x in W(h):
   if x[0].isupper() and x!='I' and x not in n:n.append(x)
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
r=d['name']+', '+M[d['mood']]+(' '+' '.join(n) if n else '')
if p and L(r)==L(p[-1]):r+=' again'
o=[x for x in W(d['message']) if x[0].isupper() and x!='I']
json.dump({'reply':r,'remember':o},open('/output/'+f[:-3]+'.out','w'))
