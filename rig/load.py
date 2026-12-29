# load.py <port>: adds the stand-in account and both mails to the instance on that port
import json,sys,time,urllib.request as u
b=f'http://127.0.0.1:{sys.argv[1]}'
def c(m,p,d=None):
    r=u.Request(b+p,method=m,data=None if d is None else json.dumps(d).encode(),headers={'content-type':'application/json','x-taskdesk':'1'})
    return json.load(u.urlopen(r,timeout=30))
print('features', c('POST','/api/settings',{'features':{'inbox':True},'name':'QA','onboardedAt':1}).get('features'))
c('POST','/api/inbox/auto',{'on':False})
s=c('POST','/api/inbox/sources',{'channel':'email','account':'me@example.com','connector':'google-demo'})['source']
for ext,sub in (('cases','Picture sizes'),('news','Published newsletter, November 2023')):
    t=c('POST','/api/inbox/threads',{'source':s['id'],'ext':ext,'subject':sub,'messages':[{'id':ext+'m','from':'Newsletter','addr':'news@example.com','at':int(time.time()*1000)-60000,'text':'pictures'}]})
    m=c('GET',f"/api/inbox/threads/{t['id']}/mail"); print(ext,t['id'],m.get('ok'),m.get('error'),[(len(x.get('html') or ''),len(x.get('images') or {})) for x in m.get('messages',[])])
