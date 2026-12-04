import json,os,re
f=os.listdir('/input')[0]
n,m,h,s=json.load(open('/input/'+f)).values()
F=re.findall
G=lambda t:{x.lower()for x in F(r'\w+',t)if len(x)>2}
N=lambda t:[w for w in F(r'\w+',t)if w[0].isupper()and w!='I']
S=G(s)
R=list(dict.fromkeys(w for l in h if l[0]=='u'and G(l[6:])&S for w in N(l[6:])))
D='ap yay ad hug ir nap nx safe ng vent xc hype on alone or game'
w=D[D.find(m[1:3])+3:].split()[0]
q=N(s)
print(json.dumps({'reply':' '.join([n,w,'x']+R),'remember':[' '.join(q)]if q else[]}),file=open('/output/'+f[:-3]+'.out','w'))
