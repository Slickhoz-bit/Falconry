import re,os,json
p=os.environ['OUT']+'/index.html'; s=open(p).read()
assert 'const APP_VER={code:0,name:"web"};' in s
s=s.replace('const APP_VER={code:0,name:"web"};','const APP_VER={code:%d,name:%s};'%(int(os.environ['VC']),json.dumps(os.environ['VN'])))
json.dump({'versionCode':int(os.environ['VC']),'versionName':os.environ['VN'],'apk':'Falconry-Permit-Exam.apk','notes':os.environ.get('NOTES','')},open(os.environ['OUT']+'/version.json','w'))
s=s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','''<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#f5f1ea" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="#1b1916" media="(prefers-color-scheme: dark)">\n<meta name="color-scheme" content="light dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'self' https://slickhoz-bit.github.io; font-src 'self'; manifest-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Falconry">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="format-detection" content="telephone=no">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">''')
s=re.sub(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts.googleapis.com[^\n]*\n','',s)
s=s.replace('font:16px/1.5 Inter,system-ui,sans-serif','font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,system-ui,sans-serif')
s=s.replace('Fraunces,Georgia,serif','"Noto Serif",Georgia,serif').replace('Fraunces,serif','"Noto Serif",Georgia,serif')
s=s.replace('.wrap{max-width:720px;margin:0 auto;padding:16px 16px 96px}','.wrap{max-width:720px;margin:0 auto;padding:calc(16px + env(safe-area-inset-top)) calc(16px + env(safe-area-inset-right)) calc(96px + env(safe-area-inset-bottom)) calc(16px + env(safe-area-inset-left))}')
s=s.replace('progress saved on this device</span>','progress saved on this phone · works offline</span>')
start=s.index('(async()=>{\n  try{\n    if(!window.claude'); end=s.index('})();',start)+5
s=s[:start]+'''if("serviceWorker" in navigator){window.addEventListener("load",()=>{navigator.serviceWorker.register("sw.js").catch(()=>{})})}
try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist()}catch(e){}'''+s[end:]
s=s.replace('  if(dbRef){clearTimeout(saveTimer);saveTimer=setTimeout(pushDb,1500)}\n','')
s=s.replace('<p class="small muted">Copy this code somewhere safe, or paste a code to restore.</p>','<p class="small muted">Progress lives on this phone only. Copy this code somewhere safe (e.g. a note or email to yourself) to move progress to another device or recover it.</p>')
assert 'claude.use("db")' not in s and 'manifest.webmanifest' in s
open(p,'w').write(s)
a=re.sub(r'<link rel="manifest"[^>]*>\n','',s)
a=re.sub(r'if\("serviceWorker" in navigator\)\{[^\n]*\n','',a)
open(os.environ['ASSET'],'w').write(a)
open(os.environ['OUT']+'/Falconry-Permit-Exam.html','w').write(a)