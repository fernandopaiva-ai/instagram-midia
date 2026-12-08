import sys,subprocess,os
F='/home/claude/fonts2/package/files/playfair-display-latin-'
D='/home/claude/fonts2/package/files/'
def html(img,lab,t,s):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PF;src:url({F}600-normal.woff2);font-weight:600}}
@font-face{{font-family:PF;src:url({F}400-italic.woff2);font-style:italic;font-weight:400}}
html,body{{margin:0;width:1080px;height:1920px;background:#131210;color:#F2F0EC;overflow:hidden}}
.ph{{position:absolute;left:0;top:190px;width:1080px;height:690px;background:url({img}) center/cover}}
.fd{{position:absolute;left:0;top:190px;width:1080px;height:690px;background:linear-gradient(#131210 0%,rgba(19,18,16,0) 14%,rgba(19,18,16,0) 62%,#131210 100%)}}
.wrap{{position:absolute;left:80px;right:80px;top:900px}}
.lab{{font-family:'DM Sans',sans-serif;font-weight:700;font-size:28px;letter-spacing:.06em;color:#D71A16;text-transform:uppercase;margin-bottom:34px}}
h1{{font-family:PF;font-weight:600;font-size:{sys.argv[1] if len(sys.argv)>1 else 92}px;line-height:1.1;margin:0}}
.rule{{height:5px;background:#D71A16;margin:36px 0}}
.s{{font-family:PF;font-style:italic;font-size:44px;line-height:1.35;color:#E8E5DF}}
.sig{{position:absolute;left:80px;top:1600px;font-family:'DM Sans',sans-serif;font-size:26px;color:#8C877E}}
</style></head><body><div class="ph"></div><div class="fd"></div>
<div class="wrap"><div class="lab">{lab}</div><h1>{t}</h1><div class="rule"></div><div class="s">{s}</div></div>
<div class="sig">@fernando_paiva</div>
<script>var w=document.querySelector("h1"),r=document.querySelector(".rule"),rg=document.createRange();rg.selectNodeContents(w);var m=0;for(const c of rg.getClientRects())m=Math.max(m,c.right-w.getBoundingClientRect().left);r.style.width=m+"px"</script></body></html>'''
jobs=[('capa_cadeira','face_c.png','Governança','Um bom executivo numa cadeira mal desenhada?','O que acontece quando a empresa não está pronta para ele.'),
      ('capa_hora_de_voo','face_h.png','Hora de voo','Por que o melhor técnico vira um péssimo gestor?','Liderança precisa ser formada.')]
for n,img,l,t,s in jobs:
    p=f'/tmp/capa/{n}.html'; open(p,'w').write(html(f'file:///tmp/capa/{img}',l,t,s))
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--virtual-time-budget=3000','--window-size=1080,1920',f'--screenshot=/tmp/capa/{n}.png','file://'+p],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
print('ok')
