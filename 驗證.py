import json,random,pathlib
p=pathlib.Path(__file__).parent
rng=random.Random(511)
cases=[]
for reason,label,count,amin,amax,nmin,nmax,tmin,tmax in [
 ('商家批次結算',0,5,10,400,5,11,4,35),('企業資產調度',0,6,250,900,1,3,35,140),('一般收款',0,17,1,220,1,5,5,120),('模擬異常匯集',1,8,5,310,4,12,2,24),('模擬異常慢速入金',1,4,100,800,1,4,40,130)]:
 for _ in range(count):
  n=rng.randint(nmin,nmax)
  total=rng.randint(amin,amax)*10**6
  t=rng.randint(tmin,tmax)
  cases.append(dict(reason=reason,label=label,inputs=[dict(address=f'S{len(cases):02}-{j}',minute=round(j*t/max(n-1,1)),sats=total//n+int(j<total%n)) for j in range(n)]))
rng.shuffle(cases)
for i,x in enumerate(cases):x['id']=f'T{i+1:02}'
(p/'測試集40件.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2))
def amount(x):return sum(e['sats'] for e in x['inputs'])/1e8
def score(x):
 n=len(set(e['address'] for e in x['inputs']))
 t=[e['minute'] for e in x['inputs']]
 dt=max(t)-min(t)
 return min(30,amount(x)*5)+min(40,n*5)+(0 if n<2 or dt>30 else 15 if dt>10 else 30)
for d in (json.loads((p/'匿名交易圖.json').read_text()),cases):
 for f in (amount,score):
  top=sorted(d,key=lambda x:(-f(x),-amount(x),x['id']))[:10]
  print(len(d),f.__name__,sum(x['label'] for x in top),[(x['id'],x['reason'],amount(x),len(x['inputs']),x['inputs'][-1]['minute']) for x in top if not x['label']])
