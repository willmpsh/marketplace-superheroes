exec(open('assets2.py').read().split("SUBT=")[0])
SUBL='Build Bank Repeat Elite · Marketplace SuperHeroes'
B=[[('Weekly ',WH),('Accountability, Coaching',CY)],[('& Deal Room ',LI),('With Rob.',WH)]]
P=[[('Weekly',WH)],[('Accountability,',CY)],[('Coaching & ',CY),('Deal',LI)],[('Room ',LI),('With Rob.',WH)]]
b=make(2880,510,2,470,480,1000,'ELITE COACHING',30,84,1500,SUBL,32,head=B)
b.save(OUT+'coaching-banner-2880x510.png',optimize=True)
p=make(2560,1440,2,1080,600,1240,'ELITE COACHING',34,108,1200,'Build Bank Repeat Elite',40,head=P)
p.save(OUT+'coaching-product-1280x720@2x.png',optimize=True); p.resize((1280,720),Image.LANCZOS).save(OUT+'coaching-product-1280x720.png',optimize=True)
