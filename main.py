import json,os,sys,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda t:re.findall(r'[^\W_]+',t)
N=lambda t:[w for w in W(t)if w!='I'and w[0].isupper()]
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
F=[f for f in os.listdir(I)if f.endswith('.in')]if os.path.isdir(I)else[]
if not F and len(sys.argv)>1:F=[sys.argv[1]];I=''
for f in F:
 c=json.load(open(os.path.join(I,f)if I else f,encoding='utf-8'))
 m=c['message'];g={w.lower()for w in W(m)if len(w)>2};r=[]
 for l in c['history']:
  if l[0]=='u'and any(len(w)>2 and w.lower()in g for w in W(l[6:])):
   for n in N(l[6:]):
    if n not in r:r.append(n)
 d=[]
 for n in N(m):
  if n not in d:d.append(n)
 s=f"Oh {c['name']}, {M[c['mood']]}! "
 if r:s+='I remember '+', '.join(r)+'. '
 s+="I'm here for you."
 e=[];u='met'
 for n in d:
  if len(u)+1+len(n)>100:e.append(u);u='met '+n
  else:u+=' '+n
 if d:e.append(u)
 os.makedirs(O,exist_ok=True)
 open(os.path.join(O,os.path.splitext(os.path.basename(f))[0]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e})+'\n')
