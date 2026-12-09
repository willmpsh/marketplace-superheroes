import os,base64
F='/tmp/claude-0/s/882070046866/scratchpad/fonts/'; M=os.path.dirname(os.path.abspath(__file__))
LOGO='data:image/png;base64,'+base64.b64encode(open(M+'/logo.png','rb').read()).decode()
CSS=f'''
@font-face{{font-family:P;src:url(file://{M}/Poppins-Regular.ttf);font-weight:400}}
@font-face{{font-family:P;src:url(file://{F}Poppins-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:P;src:url(file://{F}Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:J;src:url(file://{F}JBM-VF.ttf)}}
html,body{{margin:0;background:transparent;}}
*{{box-sizing:border-box}}
.stage{{width:880px;height:660px;display:flex;align-items:center;justify-content:center;perspective:1800px;font-family:P;color:#fff}}
.tilt{{transform:rotateY(-16deg) rotateX(4deg);transform-style:preserve-3d;filter:drop-shadow(0 40px 40px rgba(0,0,0,.55))}}
/* laptop */
.lap .lid{{width:700px;height:450px;border-radius:22px 22px 6px 6px;background:#1b1d2e;padding:14px;box-shadow:inset 0 0 0 2px #2c2f45}}
.lap .base{{width:780px;height:22px;margin:0 -40px;border-radius:0 0 26px 26px;background:linear-gradient(#2a2d42,#15172a);position:relative}}
.lap .base:after{{content:"";position:absolute;left:50%;top:0;width:120px;height:8px;margin-left:-60px;border-radius:0 0 10px 10px;background:#0f1120}}
.scr{{width:100%;height:100%;border-radius:10px;overflow:hidden;position:relative;padding:26px 28px;
 background-image:linear-gradient(rgba(127,227,245,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(127,227,245,.06) 1px,transparent 1px),radial-gradient(circle at 80% 30%,rgba(140,110,255,.28),transparent 55%),radial-gradient(circle at 10% 100%,rgba(127,227,245,.18),transparent 50%),linear-gradient(135deg,#0c1a44,#0a1032);
 background-size:26px 26px,26px 26px,100% 100%,100% 100%,100% 100%}}
/* tablet / phone */
.tab{{width:520px;height:640px;border-radius:34px;background:#1b1d2e;padding:16px;box-shadow:inset 0 0 0 2px #2c2f45}}
.pho{{width:330px;height:640px;border-radius:46px;background:#1b1d2e;padding:14px;box-shadow:inset 0 0 0 2px #2c2f45}}
.pho .scr{{border-radius:34px;padding:46px 20px 20px}}
.tab .scr{{border-radius:20px}}
.pho .notch{{position:absolute;top:12px;left:50%;width:90px;height:22px;margin-left:-45px;border-radius:12px;background:#0b0c16}}
.logo{{height:46px;display:block}}
.eye{{font-family:J;font-size:13px;letter-spacing:3px;text-transform:uppercase;color:#7fe3f5;margin-top:14px}}
.t{{font-weight:700;font-size:40px;line-height:1.02;margin-top:6px;letter-spacing:-.5px}}
.t em{{font-style:normal;color:#7fe3f5}} .t i{{font-style:normal;color:#c9b8ff}} .t u{{text-decoration:none;color:#ffd84d}}
.chips{{display:flex;gap:8px;margin-top:16px;flex-wrap:wrap}}
.chip{{font-family:J;font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#7fe3f5;border:1px solid rgba(127,227,245,.45);border-radius:999px;padding:5px 10px}}
.chip.l{{color:#c9b8ff;border-color:rgba(201,184,255,.5)}} .chip.g{{color:#ffd84d;border-color:rgba(255,216,77,.5)}}
.row{{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);margin-top:8px;font-size:13px;font-weight:600}}
.dot{{width:30px;height:30px;border-radius:8px;flex:none;background:#7fe3f5;display:flex;align-items:center;justify-content:center;color:#04121a;font-weight:700;font-size:14px}}
.dot.l{{background:#c9b8ff}} .dot.g{{background:#ffd84d}} .dot.p{{background:#ff6b8b}}
.tag{{margin-left:auto;font-family:J;font-size:10px;letter-spacing:1px;padding:3px 7px;border-radius:5px;font-weight:700}}
.tg{{background:rgba(127,227,245,.18);color:#7fe3f5}} .tr{{background:rgba(255,107,139,.2);color:#ff8fa6}} .ty{{background:rgba(255,216,77,.2);color:#ffd84d}}
.bar{{height:8px;border-radius:4px;background:rgba(255,255,255,.14);margin-top:8px}}
.split{{display:flex;gap:22px;height:100%}} .L{{flex:0 0 46%}} .R{{flex:1;display:flex;flex-direction:column;justify-content:center}}
.btn{{border-radius:10px;padding:12px 14px;font-weight:700;font-size:15px;color:#04121a;background:linear-gradient(90deg,#7fe3f5,#c9b8ff);text-align:center}}
.bub{{max-width:85%;padding:10px 12px;border-radius:14px;font-size:12.5px;line-height:1.4;margin-top:9px}}
.me{{margin-left:auto;background:linear-gradient(90deg,#7fe3f5,#a9d8ff);color:#04121a;border-bottom-right-radius:4px}}
.them{{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.12);border-bottom-left-radius:4px}}
.paper{{position:absolute;width:300px;height:400px;border-radius:10px;background:#f6f7fb;color:#151a30;padding:22px;box-shadow:0 20px 40px rgba(0,0,0,.45)}}
.paper h5{{margin:0;font-size:20px;font-weight:700}} .paper .ln{{height:7px;border-radius:4px;background:#d9dceb;margin-top:9px}}
'''
def page(dev,inner):
    if dev=='lap': body=f'<div class="lap"><div class="lid"><div class="scr">{inner}</div></div><div class="base"></div></div>'
    elif dev=='tab': body=f'<div class="tab"><div class="scr">{inner}</div></div>'
    elif dev=='pho': body=f'<div class="pho"><div class="scr"><div class="notch"></div>{inner}</div></div>'
    else: body=inner
    return f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class="stage"><div class="tilt">{body}</div></div></body></html>'
def head(eye,t,chips=''):
    return f'<img class="logo" src="{LOGO}"><div class="eye">{eye}</div><div class="t">{t}</div><div class="chips">{chips}</div>'
C=lambda s,c='':f'<span class="chip {c}">{s}</span>'
R=lambda ic,txt,tag='',cls='',tc='tg':f'<div class="row"><span class="dot {cls}">{ic}</span>{txt}{f"<span class=\"tag {tc}\">{tag}</span>" if tag else ""}</div>'
items={}
items['01-Weekly-Lead-Drops']=page('lap',f'<div class="split"><div class="L">{head("Weekly drop","Weekly <em>Lead</em> Drops",C("Your area")+C("Your niche","l"))}</div><div class="R">'
 +R('★','Plumbing Co · 4.9★','NO SITE','','tr')+R('★','Dental Studio · 4.8★','WEAK SITE','l','ty')+R('★','Auto Repair · 4.9★','NO SITE','','tr')+R('★','Salon & Spa · 4.7★','WEAK SITE','l','ty')+R('★','Roofing Pros · 4.9★','NO SITE','','tr')+'</div></div>')
items['02-2-Click-Website-Builder']=page('lap',f'<div class="split"><div class="L">{head("Done for you","<em>2-Click</em> Website Builder",C("Unlimited sites")+C("Minutes","l"))}</div><div class="R">'
 +'<div class="row"><span class="dot">1</span>Pick a lead<span class="tag tg">CLICK</span></div><div class="row"><span class="dot l">2</span>Generate site<span class="tag tg">CLICK</span></div>'
 +'<div style="margin-top:14px;border-radius:12px;background:#f6f7fb;padding:12px;color:#151a30"><div style="height:60px;border-radius:8px;background:linear-gradient(120deg,#7fe3f5,#8c6eff)"></div><div style="display:flex;gap:8px;margin-top:10px"><div style="flex:1;height:40px;border-radius:6px;background:#dfe3f0"></div><div style="flex:1;height:40px;border-radius:6px;background:#dfe3f0"></div><div style="flex:1;height:40px;border-radius:6px;background:#dfe3f0"></div></div><div class="ln" style="height:7px;border-radius:4px;background:#d9dceb;margin-top:10px"></div></div><div class="btn" style="margin-top:12px">Ready to launch ✓</div></div></div>')
tiles=''.join(f'<div style="border-radius:8px;overflow:hidden;background:#f6f7fb;height:78px"><div style="height:30px;background:linear-gradient(120deg,{a},{b})"></div><div style="height:6px;margin:8px 8px 0;border-radius:3px;background:#d9dceb"></div><div style="height:6px;margin:6px 30px 0 8px;border-radius:3px;background:#d9dceb"></div></div>' for a,b in [('#7fe3f5','#8c6eff'),('#ffd84d','#ff8a5b'),('#c9b8ff','#5b6cff'),('#34e8b0','#2a7fff'),('#ff8fbf','#8c6eff'),('#ffd84d','#c9b8ff')])
items['03-Five-Figure-Websites']=page('lap',f'<div class="split"><div class="L">{head("12 monthly drops","<em>Five-Figure</em> Websites",C("New each month")+C("High-end design","g"))}</div><div class="R"><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{tiles}</div></div></div>')
bars=''.join(f'<div style="flex:1;border-radius:6px 6px 0 0;height:{h}%;background:{c}"></div>' for h,c in [(35,'#7fe3f5'),(55,'#7fe3f5'),(45,'#7fe3f5'),(80,'#ff6b8b'),(95,'#ff6b8b'),(70,'#ff6b8b')])
items['04-Low-Hanging-Fruit-Report']=page('tab',f'{head("Opportunity report","<em>Low-Hanging</em> Fruit Report")}<div style="margin-top:22px;padding:16px;border-radius:14px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1)"><div style="font-size:14px;font-weight:600">Customers you are missing online</div><div style="display:flex;align-items:flex-end;gap:10px;height:170px;margin-top:14px">{bars}</div><div style="display:flex;gap:16px;margin-top:12px;font-family:J;font-size:11px;color:#b7bfd0"><span style="color:#7fe3f5">■ Found you</span><span style="color:#ff8fa6">■ Missed</span></div></div><div class="btn" style="margin-top:16px">Fix this for me →</div>')
items['05-Personalized-Outreach-Scripts']=page('pho',f'<img class="logo" style="height:38px" src="{LOGO}"><div class="eye" style="font-size:11px">Outreach scripts</div><div class="t" style="font-size:28px">Personalized <em>Scripts</em></div><div class="chips" style="gap:5px">{C("Walk-in")}{C("Phone","l")}{C("Email")}{C("Text","g")}</div>'
 +'<div class="bub them">Hi Sarah, I noticed your reviews are amazing but customers can\'t find a website for you…</div><div class="bub me">Tailored to the business ✓</div><div class="bub them">Want me to show you what you\'re missing?</div><div class="bub me">Country-safe ✓</div>')
items['06-Client-Invoicing-Proposals']=page('none','<div style="position:relative;width:640px;height:470px">'
 +f'<div class="paper" style="left:0;top:40px;transform:rotate(-8deg)"><h5>Proposal</h5><div style="font-family:J;font-size:10px;color:#6b7190;margin-top:4px">FOR: CLIENT BUSINESS</div>'+'<div class="ln"></div>'*6+'<div style="margin-top:16px;padding:10px;border-radius:8px;background:#e9ecf7;font-weight:700;font-size:14px">Your price: $____</div></div>'
 +f'<div class="paper" style="left:300px;top:20px;transform:rotate(6deg)"><img src="{LOGO}" style="height:36px"><h5 style="margin-top:8px">Invoice</h5>'+'<div class="ln"></div>'*4+'<div style="margin-top:14px;display:flex;gap:8px"><div style="flex:1;padding:10px;border-radius:8px;background:#7fe3f5;font-weight:700;font-size:12px">50% now</div><div style="flex:1;padding:10px;border-radius:8px;background:#c9b8ff;font-weight:700;font-size:12px">50% at go-live</div></div><div style="margin-top:14px;padding:10px;border-radius:8px;background:#151a30;color:#fff;text-align:center;font-weight:700;font-size:13px">Pay now</div></div></div>')
items['07-AI-Tech-Setup-Coach']=page('pho',f'<img class="logo" style="height:38px" src="{LOGO}"><div class="eye" style="font-size:11px">24/7 on demand</div><div class="t" style="font-size:28px">AI Tech <em>Setup Coach</em></div>'
 +'<div class="bub me" style="margin-top:18px">It\'s 10pm. How do I point my domain at the new site?</div><div class="bub them">Easy. Step 1: log in to your domain provider. Step 2: open DNS settings. Step 3: add this record…</div><div class="bub me">Done. It worked!</div><div class="chips">'+C("Plain English")+C("Instant","l")+'</div>')
items['08-First-Client-Build']=page('lap',f'<div class="split"><div class="L">{head("End to end with our team","<u>First Client</u> Build",C("Built with you","g")+C("Written + video","l"))}</div><div class="R">'
 +R('✓','You get the yes','DONE','g','ty')+R('✓','We build the website','DONE','g','ty')+R('✓','We wire the backend service','DONE','g','ty')+R('▶','Written + video breakdown','YOURS','l','tg')+'<div class="btn" style="margin-top:12px;background:linear-gradient(90deg,#ffd84d,#ffb86b)">Cash in the door</div></div></div>')
svc=''.join(f'<div style="border-radius:10px;padding:10px;height:70px;background:{"rgba(127,227,245,.16)" if i<3 else "rgba(255,255,255,.05)"};border:1px solid {"rgba(127,227,245,.5)" if i<3 else "rgba(255,255,255,.1)"};font-size:11px;font-weight:600"><div style="font-family:J;font-size:10px;color:{"#7fe3f5" if i<3 else "#9aa3b5"}">{"UNLOCKED" if i<3 else "COMING"}</div>Service {i+1}</div>' for i in range(8))
items['09-AI-Backend-Services-Suite']=page('lap',f'<div class="split"><div class="L">{head("8 plug-in services","AI Backend <i>Services Suite</i>",C("Monthly clients","l")+C("+1 every 2 months"))}</div><div class="R"><div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">{svc}</div></div></div>')
st=''.join(f'<div style="border-radius:10px;padding:9px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);font-size:10.5px;font-weight:600"><div class="dot {c}" style="width:22px;height:22px;font-size:11px;margin-bottom:5px">✦</div>Service</div>' for c in ['','l','g','','l','g'])
items['10-Showcase-Portfolio-Site']=page('pho',f'<img class="logo" style="height:38px" src="{LOGO}"><div class="eye" style="font-size:11px">Your showcase site</div><div class="t" style="font-size:28px">See it <em>in action</em></div><div style="margin-top:14px;height:90px;border-radius:12px;background:linear-gradient(120deg,#7fe3f5,#8c6eff)"></div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:7px;margin-top:10px">{st}</div><div class="btn" style="margin-top:12px;font-size:13px">Tap to try it</div>')
items['11-40M-Copywriter']=page('lap',f'<div class="split"><div class="L">{head("$40M+ copy engine","Your <em>$40M</em> Copywriter",C("Tested copy")+C("Baked in","l"))}</div><div class="R"><div style="border-radius:12px;background:#f6f7fb;color:#151a30;padding:16px">'
 +'<div style="font-family:J;font-size:10px;color:#6b7190">HEADLINE</div><div style="font-weight:700;font-size:18px;line-height:1.2;margin-top:4px">Same-day plumbing you can actually rely on</div><div class="ln" style="height:7px;border-radius:4px;background:#d9dceb;margin-top:12px"></div><div style="height:7px;border-radius:4px;background:#d9dceb;margin-top:8px;width:80%"></div><div style="height:7px;border-radius:4px;background:#d9dceb;margin-top:8px;width:90%"></div></div>'
 +'<div class="btn" style="margin-top:12px">✍ Write it for me</div></div></div>')
items['12-Human-Tech-Specialist']=page('pho',f'<img class="logo" style="height:38px" src="{LOGO}"><div class="eye" style="font-size:11px"># elite-tech-help</div><div class="t" style="font-size:28px">Human <em>Tech</em> Specialist</div>'
 +'<div class="bub me" style="margin-top:16px">My service install is throwing an error 😩</div><div style="display:flex;gap:8px;align-items:flex-end;margin-top:10px"><div class="dot g" style="width:30px;height:30px;border-radius:50%">N</div><div class="bub them" style="margin-top:0"><b style="color:#ffd84d">Norberto</b> · Tech Specialist<br>On it. Jumping into your build now.</div></div><div class="bub me">Legend, fixed! 🙌</div>')
vid=''.join(f'<div style="border-radius:10px;height:96px;background:linear-gradient(160deg,rgba(255,255,255,.1),rgba(255,255,255,.03));border:1px solid {b};display:flex;align-items:center;justify-content:center"><div class="dot {c}" style="border-radius:50%;width:38px;height:38px">●</div></div>' for c,b in [('g','#ffd84d'),('','rgba(255,255,255,.12)'),('l','rgba(255,255,255,.12)'),('','rgba(255,255,255,.12)'),('l','rgba(255,255,255,.12)'),('','rgba(255,255,255,.12)')])
items['13-Weekly-Elite-Coaching-Deal-Room']=page('lap',f'<div class="split"><div class="L">{head("Live every week · 12 months","Elite Coaching &amp; <u>Deal Room</u>",C("Hot seats","g")+C("Live deals")+C("90-day plans","l"))}</div><div class="R"><div style="display:flex;justify-content:space-between;font-family:J;font-size:11px;margin-bottom:8px"><span style="color:#ff8fa6">● LIVE</span><span style="color:#9aa3b5">WEEKLY DEAL ROOM</span></div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px">{vid}</div></div></div>')
os.makedirs(M+'/html',exist_ok=True)
for k,v in items.items(): open(f'{M}/html/{k}.html','w').write(v)
print(len(items))
