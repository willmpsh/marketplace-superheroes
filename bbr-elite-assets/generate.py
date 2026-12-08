import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
F='/tmp/claude-0/s/882070046866/scratchpad/fonts/'
OUT='/home/user/marketplace-superheroes/bbr-elite-assets/'
L=Image.open('logo3.webp').convert('RGBA'); L=L.crop(L.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox())
CY=(127,227,245); LI=(201,184,255); WH=(255,255,255); SUB=(170,182,210)
def font(name,size,wght=None):
    f=ImageFont.truetype(F+name,size)
    if wght: f.set_variation_by_axes([wght])
    return f
def bg(w,h,s):
    yy,xx=np.mgrid[0:h,0:w].astype(float); t=xx/w; v=yy/h
    c0=np.array([10,24,60.]); c1=np.array([14,32,74.]); c2=np.array([30,32,84.])
    base=c0*(1-t[...,None])+c1*t[...,None]
    k=np.clip((t-.55)*1.6,0,1)*np.clip(v*1.2,0,1); base=base*(1-k[...,None])+c2*k[...,None]
    # cyan glow behind logo
    d=np.sqrt(((xx-w*.17)/(w*.22))**2+((yy-h*.45)/(h*.8))**2); g=np.clip(1-d,0,1)**2*.25
    base=base*(1-g[...,None])+np.array(CY)*g[...,None]
    gs=round(48*s); gr=((xx%gs)<max(1,s))|((yy%gs)<max(1,s))
    base[gr]=base[gr]*.94+np.array(CY)*.06
    return Image.fromarray(base.round().clip(0,255).astype('uint8')).convert('RGBA')
def logo(c,h,cx,cy):
    w=round(L.width*h/L.height); lg=L.resize((w,h),Image.LANCZOS); x,y=round(cx-w/2),round(cy-h/2)
    sh=Image.new('RGBA',c.size,(0,0,0,0)); m=Image.new('RGBA',lg.size,(0,0,0,255)); m.putalpha(lg.getchannel('A').point(lambda v:v*.6))
    sh.paste(m,(x,y+round(h*.03)),m); c=Image.alpha_composite(c,sh.filter(ImageFilter.GaussianBlur(h*.04))); c.alpha_composite(lg,(x,y)); return c
def pill(d,x,y,text,size,s):
    f=font('JBM-VF.ttf',size,600); tw=d.textlength(text,font=f)+ (len(text)-1)*size*.18
    ph=round(size*2.3); pw=round(tw+size*2.4)
    d.rounded_rectangle([x,y,x+pw,y+ph],radius=ph//2,fill=(127,227,245,22),outline=(127,227,245,150),width=max(1,round(s*1.2)))
    cx=x+size*1.2
    for ch in text:
        d.text((cx,y+ph/2),ch,font=f,fill=CY,anchor='lm'); cx+=d.textlength(ch,font=f)+size*.18
    return y+ph
def rich(d,x,y,lines,size,maxw,lh=1.14):
    f=font('Poppins-Bold.ttf',size); asc=f.getmetrics()[0]
    for ln in lines:
        cx=x
        for txt,col in ln:
            d.text((cx,y+asc),txt,font=f,fill=col,anchor='ls'); cx+=d.textlength(txt,font=f)
        y+=round(size*lh)
    return y
def _old(d,x,y,segs,size,maxw,lh=1.12):
    f=font('Poppins-Bold.ttf',size); words=[]
    for txt,col in segs:
        for w_ in txt.split(' '):
            if w_: words.append((w_,col))
    lines=[[]]; cur=0; sp=d.textlength(' ',font=f)
    for w_,col in words:
        ww=d.textlength(w_,font=f)
        if lines[-1] and cur+sp+ww>maxw: lines.append([]); cur=0
        cur+= (sp if lines[-1] else 0)+ww; lines[-1].append((w_,col))
    for ln in lines:
        cx=x
        for w_,col in ln:
            d.text((cx,y),w_,font=f,fill=col,anchor='lt'); cx+=d.textlength(w_,font=f)+sp
        y+=round(size*lh)
    return y
HEAD=[[('Done-For-You ',WH),('Leads & Websites.',CY)],[('We Do The ',WH),('Heavy Lifting.',LI)]]
HEAD3=[[('Done-For-You',WH)],[('Leads & Websites.',CY)],[('We Do The ',WH),('Heavy',LI)],[('Lifting.',LI)]]
def make(W,H,s,logo_h,logo_cx,tx,pill_t,psz,hsz,maxw,sub,ssz,head=HEAD,gap=1.0):
    c=bg(W,H,s); c=logo(c,logo_h,logo_cx,H/2).convert('RGB'); d=ImageDraw.Draw(c,'RGBA')
    # measure block height for vertical centering
    tmp=Image.new('RGBA',(W,H)); td=ImageDraw.Draw(tmp)
    y_end=rich(td,0,0,head,hsz,maxw); blk=round(psz*2.3)+round(hsz*.5*gap)+y_end+(round(ssz*1.8) if sub else 0)
    y=(H-blk)/2
    y=pill(d,tx,y,pill_t,psz,s)+round(hsz*.5*gap)
    y=rich(d,tx,y,head,hsz,maxw)
    if sub: d.text((tx,y+round(ssz*1.1)),sub,font=font('Montserrat-VF.ttf',ssz,600),fill=SUB,anchor='lt')
    return c.convert('RGB')
SUBT='Weekly Elite coaching with Rob Smoliak · Marketplace SuperHeroes'
# banner: same 5.65:1 shape as the existing BBR banner
b=make(2880,510,2,470,480,1000,'WELCOME TO BBR ELITE',30,84,1500,SUBT,32)
b.save(OUT+'kajabi-banner-2880x510.png',optimize=True)
# product image 1280x720 at 2x
p=make(2560,1440,2,1080,600,1240,'WELCOME TO BBR ELITE',34,118,1200,'Weekly Elite coaching with Rob Smoliak',40,head=HEAD3)
p.save(OUT+'kajabi-product-1280x720@2x.png',optimize=True); p.resize((1280,720),Image.LANCZOS).save(OUT+'kajabi-product-1280x720.png',optimize=True)
# email header 650x160 at 2x
e=make(1300,320,2,290,215,420,'BUILD BANK REPEAT ELITE',17,50,840,None,0,head=HEAD,gap=.8)
d=ImageDraw.Draw(e)
for i in range(4): d.line([(0,319-i),(1300,319-i)],fill=(140,110,255))
e.save(OUT+'email-header-650x160@2x.png',optimize=True); e.resize((650,160),Image.LANCZOS).save(OUT+'email-header-650x160.png',optimize=True)
print('ok')
