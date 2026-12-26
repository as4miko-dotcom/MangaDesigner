"""src/index.html と fonts/ から、オフラインで動く manga-shiage.html を作る。
使い方: python build.py （Python 3 だけで動く）"""
import base64,re
from pathlib import Path
R=Path(__file__).resolve().parent
F={'delagothicone':'Dela Gothic One','notosansjp':'Noto Sans JP','pottaone':'Potta One','rampartone':'Rampart One','reggaeone':'Reggae One','rocknrollone':'RocknRoll One','shipporiantiqueb1':'Shippori Antique B1','yuseimagic':'Yusei Magic','zenantique':'Zen Antique'}
css=''
for k,n in F.items():
    d=(R/'fonts'/(k+'.woff2')).read_bytes()
    css+="@font-face{font-family:'%s';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(n,'100 900' if k=='notosansjp' else '400',base64.b64encode(d).decode())
s=(R/'src/index.html').read_text(encoding='utf-8')
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',s); assert n==1
r('<meta charset="utf-8">','''<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src blob: data:; font-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'">''')
r("async function save(filename,data){","async function save(filename,data){const a=document.createElement('a'),u=URL.createObjectURL(data);a.href=u;a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),60000);msg('ダウンロードに保存しました');return true;")
s,n=re.subn(r"async function save\(filename,data\)\{(.*?return true;).*?\n.*?\n",r"async function save(filename,data){\1}\n",s,count=1); assert n==1
s,n=re.subn(r"let dl=null;const dlp=.*\n","",s); assert n==1
r("start();\n}","navigator.storage?.persist?.().catch(()=>{});\nstart();\n}")
# fonts last so the code stays readable at the top
r('</body></html>','<style>\n'+css+'</style></body></html>')
(R/'manga-shiage.html').write_text(s,encoding='utf-8',newline='\n')
print('manga-shiage.html を作りました')
