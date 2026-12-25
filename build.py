import math, random, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
random.seed(7)
N='node_modules/@fontsource/'
def load(p):
    f=TTFont(N+p); return (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
F={'d':load('syne/files/syne-latin-800-normal.woff2'),
   'h':load('syne/files/syne-latin-700-normal.woff2'),
   'i':load('instrument-serif/files/instrument-serif-latin-400-italic.woff2'),
   'm':load('jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2'),
   'b':load('jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2')}
INK,PANEL,LINE,ORC,ROSE,MINT,PAPER,MUTE,GOLD='#0D0A14','#151020','#2C2240','#B77BFF','#FF4F8B','#4FF0D0','#F3ECFF','#A294BF','#E9C27D'
DEFS={}
def width(s,f,size,ls=0):
    gs,cm,u=F[f]; return sum(gs[cm.get(ord(c),cm[32])].width*size/u+ls for c in s)-ls
def T(x,y,s,f,size,fill,ls=0,a='start',extra=''):
    gs,cm,u=F[f]; w=width(s,f,size,ls)
    x-= w/2 if a=='middle' else w if a=='end' else 0
    k=size/u; out=[]; cx=0
    for c in s:
        g=cm.get(ord(c),cm[32]); gid=f'{f}{ord(c):x}'
        p=SVGPathPen(gs); gs[g].draw(p); d=p.getCommands()
        if d:
            DEFS[gid]=d; out.append(f'<use href="#{gid}" x="{cx:.0f}"/>')
        cx+=gs[g].width+ls/k
    return f'<g transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})" fill="{fill}" {extra}>{"".join(out)}</g>'
def save(name,w,h,body,label,css='',defs='',d='assets'):
    used={k:v for k,v in DEFS.items() if f'href="#{k}"' in body}
    g=''.join(f'<path id="{k}" d="{v}"/>' for k,v in used.items())
    open(f'{d}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><title>{label}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{g}{defs}</defs>{body}</svg>')
R=lambda x,y,w,h,fill,rx=0,ex='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {ex}/>'
L=lambda x1,y1,x2,y2,c=LINE,sw=1,ex='':f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" {ex}/>'
C=lambda x,y,r,fill,ex='':f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" {ex}/>'
GRAD=f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PAPER}"/><stop offset=".45" stop-color="{ORC}"/><stop offset="1" stop-color="{ROSE}"/></linearGradient>'

def ARROW(x,y,c): return f'<path d="M{x} {y}h16m-6-6l6 6-6 6" fill="none" stroke="{c}" stroke-width="2"/>'
# HERO
W,H=900,560
b=R(0,0,W,H,INK,22)
for x in range(30,W,42): b+=L(x,0,x,H,'#171122')
for y in range(14,H,42): b+=L(0,y,W,y,'#171122')
b+=f'<circle cx="768" cy="232" r="260" fill="url(#glow)"/>'
b+=T(40,44,'PORTFOLIO — VOL. 01','b',13,PAPER,3)+T(W-40,44,'SOFTWARE × ARTIFICIAL INTELLIGENCE','m',13,MUTE,2,'end')
b+=L(40,62,W-40,62,LINE,1)
# orbit system
cx,cy=768,232
for r,c,dash,dur in [(112,LINE,'2 7',60),(92,ORC,'90 14 6 14',40),(70,ROSE,'40 10',26)]:
    b+=f'<circle class="spin" style="animation-duration:{dur}s;transform-origin:{cx}px {cy}px" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-opacity=".65" stroke-dasharray="{dash}"/>'
pts=[[(cx-48,cy+dy) for dy in (-42,0,42)],[(cx,cy+dy) for dy in (-54,-18,18,54)],[(cx+48,cy+dy) for dy in (-28,28)]]
i=0
for a_,bb in zip(pts,pts[1:]):
    for p in a_:
        for q in bb:
            i+=1
            b+=L(*p,*q,'#4A3670',1)
            if i%3==0: b+=L(*p,*q,MINT,1.6,'class="flow" style="animation-delay:-%.1fs"'%random.uniform(0,3))
for j,col in enumerate(pts):
    for n,p in enumerate(col):
        b+=C(*p,9,INK,f'stroke="{[ORC,MINT,ROSE][j]}" stroke-width="2"')+C(*p,3.5,[ORC,MINT,ROSE][j],f'class="pulse" style="animation-delay:-{(j+n*.6)%3}s"')
b+=T(862,cy+146,'FIG. 1 — A SYSTEM THAT LEARNS','m',11,MUTE,2,'end')
b+=T(42,138,'hello, I am','i',34,MUTE)
b+=T(36,268,'ZEINA','d',116,'url(#gu)',-1)
b+=T(42,318,'WAEL MOHAMED','h',34,PAPER,6)
b+=L(42,345,122,345,ROSE,4)
b+=T(40,424,'Backends that hold.','i',54,PAPER)
b+=T(40,478,'Models that learn.','i',54,MINT)
b+=R(48+width('Models that learn.','i',54),446,3,34,MINT,0,'class="blink"')
b+=L(40,508,W-40,508,LINE)
for k,(n,t) in enumerate([('01','BACKEND'),('02','.NET'),('03','MACHINE LEARNING'),('04','SOFTWARE ENGINEERING')]):
    x=[40,205,335,590][k]; b+=T(x,536,n,'b',13,ROSE)+T(x+28,536,t,'m',13,PAPER,1.5)
css='.spin{animation:s linear infinite}@keyframes s{to{transform:rotate(360deg)}}.flow{stroke-dasharray:8 120;animation:f 3s linear infinite}@keyframes f{from{stroke-dashoffset:128}to{stroke-dashoffset:0}}.pulse{animation:p 3s ease-in-out infinite}@keyframes p{50%{opacity:.2}}.blink{animation:k 1.1s steps(1) infinite}@keyframes k{50%{opacity:0}}'
# gradient in glyph units
gu=f'<linearGradient id="gu" gradientUnits="userSpaceOnUse" x1="0" y1="800" x2="3400" y2="0"><stop offset="0" stop-color="{PAPER}"/><stop offset=".45" stop-color="{ORC}"/><stop offset="1" stop-color="{ROSE}"/></linearGradient>'
glow=f'<radialGradient id="glow"><stop offset="0" stop-color="{ORC}" stop-opacity=".22"/><stop offset="1" stop-color="{ORC}" stop-opacity="0"/></radialGradient>'
save('hero',W,H,b,'Zeina Wael Mohamed, Software and AI Engineering Student. Backends that hold. Models that learn.',css,gu+glow)

# TICKER
items=['PYTHON','C#','.NET','ASP.NET CORE','SQL SERVER','MACHINE LEARNING','CLEAN ARCHITECTURE','ENTITY FRAMEWORK','JWT']
seq='';x=0
for n,t in enumerate(items):
    seq+=T(x,29,t,'b',14,INK,3); x+=width(t,'b',14,3)+22; seq+=T(x,29,'/','b',14,INK); x+=30
b=R(0,0,900,44,ORC,8)+f'<svg x="0" y="0" width="900" height="44"><g class="run">{seq}<g transform="translate({x:.0f} 0)">{seq}</g></g></svg>'
save('ticker',900,44,b,', '.join(items),f'.run{{animation:r 30s linear infinite}}@keyframes r{{to{{transform:translateX(-{x:.0f}px)}}}}')

# HEADERS
for slug,num,title,sub,col in [('h-about','01','THE PERSON','ask the API',ORC),('h-stack','02','THE STACK','one request, top to bottom',MINT),('h-work','03','SELECTED WORK','things with moving parts',ROSE),('h-now','04','IN PROGRESS','compiling',ORC),('h-signals','05','SIGNALS','the commit trail',MINT),('h-contact','06','SAY HELLO','the line is open',ROSE)]:
    b=R(0,0,900,86,INK,14)+R(0,22,5,42,col)
    b+=T(30,52,num,'b',15,col)+T(72,56,title,'d',34,PAPER,1)+T(870,54,sub,'i',27,MUTE,0,'end')
    b+=L(92+width(title,'d',34,1),43,850-width(sub,'i',27),43,LINE,1,'stroke-dasharray="3 6"')
    save(slug,900,86,b,f'{num} {title.title()}')

# STACK
b=R(0,0,900,560,INK,18)
layers=[('L1','INTERFACE',['JavaScript','HTML / CSS','Bootstrap','Razor'],ORC),
 ('L2','API',['ASP.NET Core MVC','C#','JWT Auth'],ROSE),
 ('L3','CORE',['.NET','Clean Architecture'],PAPER),
 ('L4','DATA',['SQL Server','EF Core','LINQ','Supabase'],MINT)]
for k,(n,name,chips,col) in enumerate(layers):
    y=28+k*106
    b+=R(70,y,570,88,PANEL,10,f'stroke="{LINE}"')+R(70,y,4,88,col)
    b+=T(94,y+30,n,'b',13,col)+T(126,y+31,name,'h',17,PAPER,2)
    x=94
    for c in chips:
        w=width(c,'m',14)+24; b+=R(x,y+45,w,29,INK,6,f'stroke="{col}" stroke-opacity=".5"')+T(x+12,y+64,c,'m',14,PAPER); x+=w+9
b+=L(38,40,38,424,LINE,2)
for k in range(4): b+=C(38,72+k*106,6,INK,f'stroke="{layers[k][3]}" stroke-width="2"')+L(44,72+k*106,70,72+k*106)
b+=C(38,40,5,MINT,'class="req"')
b+=R(664,28,208,406,PANEL,10,f'stroke="{ORC}" stroke-dasharray="6 5"')
b+=T(686,60,'INTELLIGENCE','h',17,ORC,2)+T(686,87,'the second brain','i',21,MUTE)
for k,c in enumerate(['Python','Machine Learning','Data Mining','Info Retrieval']):
    y=108+k*44; b+=R(686,y,164,36,INK,6,f'stroke="{ORC}" stroke-opacity=".6"')+T(768,y+23,c,'m',14,PAPER,0,'middle')
for k in range(9):
    x=690+k*19; h=14+k*k*1.25
    b+=R(x,410-h,10,h,ORC,2,f'class="bar" style="animation-delay:-{k*.2}s"')
b+=T(38,482,'POST /idea','b',15,MINT)+T(150,482,'interface  ·  API  ·  core  ·  data','m',15,MUTE)+T(862,482,'201 Created','b',15,ROSE,0,'end')
b+=L(38,508,862,508,LINE)+T(38,536,'Layers stay honest: dependencies point inward, toward the core.','i',23,PAPER)
save('stack',900,560,b,'Tech stack. Interface: JavaScript, HTML, CSS, Bootstrap, Razor. API: ASP.NET Core MVC, C#, JWT. Core: .NET, Clean Architecture. Data: SQL Server, EF Core, LINQ, Supabase. Intelligence: Python, Machine Learning, Data Mining.',
 '.req{animation:q 4s cubic-bezier(.6,0,.4,1) infinite}@keyframes q{to{transform:translateY(384px)}}.bar{animation:v 3s ease-in-out infinite}@keyframes v{50%{opacity:.3}}')

# PROJECT CARDS
def card(slug,num,title,tag,lines,stack,col,art,label):
    b=R(1,1,438,328,INK,16,f'stroke="{LINE}"')+f'<svg x="1" y="1" width="438" height="128">{R(0,0,438,140,PANEL,16)}{art}</svg>'
    b+=R(1,129,438,2,col)
    b+=T(24,32,num,'b',13,col)+T(416,32,tag,'m',11,PAPER,2,'end')
    b+=T(24,170,title,'d',min(25,25*390/width(title,'d',25)),PAPER)
    for i,l in enumerate(lines):
        assert width(l,'m',13)<396,l
        b+=T(24,200+i*21,l,'m',13,MUTE)
    b+=L(24,282,416,282)+T(24,308,stack,'b',12,col)+ARROW(400,302,PAPER)
    assert width(stack,'b',12)<360,stack
    save(slug,440,330,b,label,'.d{stroke-dasharray:6 8;animation:d 2s linear infinite}@keyframes d{to{stroke-dashoffset:-28}}')

# 1 IR: query vector and neighbours
art=''
for k in range(46):
    x,y=random.randint(20,420),random.randint(44,118); near=math.hypot(x-219,(y-82)*2)<120
    if near: art+=L(219,82,x,y,MINT,1,'class="d" stroke-opacity=".6"')
    art+=C(x,y,4 if near else 2.5,MINT if near else '#5B3E8C')
art+=C(219,82,13,INK,f'stroke="{PAPER}" stroke-width="2.5"')+L(228,91,242,105,PAPER,3)
card('p-ir','P.01','Book Search Engine','AI · RETRIEVAL',['TF-IDF, semantic and hybrid search over','1,000 books. MiniLM runs in the browser;','nDCG@10: 0.78 semantic vs 0.69 TF-IDF.'],'PYTHON · ONNX · JAVASCRIPT',MINT,art,'Book Search Engine, information retrieval project')
# 2 ML: regression line and class bars
art=''
for k in range(34):
    x=30+k*6.6; art+=C(x,112-k*1.9+random.uniform(-10,10),2.5,ORC)
art+=L(30,114,250,48,PAPER,2,'class="d"')
for k,h in enumerate([74,52,24]):
    art+=R(300+k*38,116-h,26,h,[ORC,ROSE,MINT][k],3)
card('p-ml','P.02','Two Questions, One Pipeline','TEAM OF 6',['Delivery time regression (R² 0.821) and','irrigation need classification with SVM','(84.6% accuracy, macro F1 0.757).'],'MACHINE LEARNING · SCIKIT-LEARN',ORC,art,'Machine learning project: regression and classification')
# 3 Flight
art=''.join(C(random.randint(10,430),random.randint(8,120),random.choice([1,1.5,2]),MUTE) for _ in range(36))
art+=f'<path class="d" d="M50 104 Q219 -20 388 90" fill="none" stroke="{ROSE}" stroke-width="2"/>'+C(50,104,6,ROSE)+C(388,90,6,ROSE)
art+=f'<circle r="6" fill="{PAPER}"><animateMotion dur="6s" repeatCount="indefinite" path="M50 104 Q219 -20 388 90"/></circle>'
card('p-flight','P.03','Flight Booking System','TEAM PROJECT',['Flight booking web app with admin area.','My part: the user account side, from','profile and dashboard to my bookings.'],'ASP.NET CORE MVC · EF CORE · SQL',ROSE,art,'Flight Booking System team project')
# 4 CineMax: film strip
art=R(0,48,440,70,'#2A1F14')
for x in range(8,440,26): art+=R(x,52,12,8,INK,2)+R(x,106,12,8,INK,2)
for k in range(5): art+=R(14+k*86,66,70,34,[GOLD,ROSE,ORC,MINT,GOLD][k],4,f'opacity=".75"')
card('p-cinemax','P.04','CineMax','BACKEND',['Cinema web app with an admin area for','movies, actors, categories and tickets,','built on a layered service design.'],'ASP.NET CORE MVC · EF CORE · SQL',GOLD,art,'CineMax cinema web app')
# 5 Maktabaty: shelf
art=''; x=40
while x<400:
    w=random.randint(11,24); h=random.randint(44,70); c=random.choice([ORC,ROSE,'#5B3E8C',MINT,'#3B2A5C'])
    art+=R(x,112-h,w,h,c,2)+R(x+3,120-h,w-6,2,INK); x+=w+5
art+=L(30,113,410,113,PAPER,2)
card('p-maktabaty','P.05','Maktabaty','LIVE DEMO',['Arabic + English digital library for a','girls\' secondary school: catalogue, PDF','reader and admin sign-in.'],'JAVASCRIPT · SUPABASE',ORC,art,'Maktabaty school digital library')
# 6 Health-Link: pulse
art=f'<path class="d" d="M20 82 H130 l14 -30 18 62 18 -46 12 14 H262 l14 -22 16 40 12 -18 H420" fill="none" stroke="{MINT}" stroke-width="2.5"/>'+C(420,82,5,MINT)
card('p-health','P.06','Health-Link','UI PROTOTYPE',['Healthcare platform prototype: patient,','doctor, blood bank and admin screens,','designed from written requirements.'],'HTML · CSS · JAVASCRIPT',MINT,art,'Health-Link healthcare platform prototype')

# CONTACT + FOOTER
for slug,a_,c,col in [('c-linkedin','LinkedIn','connect',ORC),('c-email','Email','write to me',ROSE),('c-portfolio','Portfolio','see the site',MINT)]:
    b=R(1,1,208,72,INK,12,f'stroke="{col}" stroke-opacity=".7"')+T(20,35,a_,'h',20,PAPER)+T(20,57,c,'i',18,col)+f'<path d="M174 44 L188 30 M177 30 H188 V41" fill="none" stroke="{col}" stroke-width="2"/>'
    save(slug,210,74,b,a_)
b=R(0,0,900,150,INK,18)
wave=' '.join(f'{x},{75+30*math.sin(x/38)*math.exp(-((x-450)/190)**2):.1f}' for x in range(0,901,6))
b+=f'<polyline points="{wave}" fill="none" stroke="{ORC}" stroke-opacity=".35" stroke-width="2"/>'
b+=R(190,34,520,82,INK,0,'opacity=".86"')+T(450,75,'Still building. Come back soon.','i',34,PAPER,0,'middle')+T(450,107,'return Ok("thanks for scrolling");','m',13,MINT,0,'middle')
save('footer',900,150,b,'Still building. Come back soon.')

# Seeds, replaced by the workflow on first run
for n,t,w,h in [('stats','GitHub stats',440,195),('top-langs','Top languages',440,195),('snake','Contribution snake',880,150)]:
    b=R(0,0,w,h,INK,10)+T(w/2,h/2-4,t,'h',20,PAPER,0,'middle')+T(w/2,h/2+24,'run the "Profile art" workflow once','m',12,MUTE,0,'middle')
    if not os.path.exists(f'profile/{n}.svg'): save(n,w,h,b,t+' pending',d='profile')
