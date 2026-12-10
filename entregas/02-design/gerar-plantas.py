import sys
OX, OY = 300, 2900  # svg cm: façade line at OY; x=0 at OX
def X(x): return OX + x*100
def Y(y): return OY - y*100
out = []
def add(s): out.append(s)
def rect(x0,y0,x1,y1,fill="none",stroke="#333",sw=2,dash=None,op=1,rx=0):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{(x1-x0)*100:.1f}" height="{(y1-y0)*100:.1f}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"{d}/>')
def line(x0,y0,x1,y1,stroke="#000",sw=2,dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(x,y,r,fill="none",stroke="#333",sw=2,dash=None,op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*100:.1f}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def text(x,y,s,size=16,anchor="middle",fill="#222",weight="normal",rot=0):
    t = f' transform="rotate({rot} {X(x):.1f} {Y(y):.1f})"' if rot else ''
    add(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}" font-family="Arial, Helvetica, sans-serif" dominant-baseline="middle"{t}>{s}</text>')
def dimh(x0,x1,y,label,off=0):
    yy=y
    line(x0,yy,x1,yy,"#555",1.5); line(x0,yy-0.08,x0,yy+0.08,"#555",1.5); line(x1,yy-0.08,x1,yy+0.08,"#555",1.5)
    text((x0+x1)/2,yy-0.14+off,label,15,fill="#333")
def dimv(y0,y1,x,label,side=-1):
    line(x,y0,x,y1,"#555",1.5); line(x-0.08,y0,x+0.08,y0,"#555",1.5); line(x-0.08,y1,x+0.08,y1,"#555",1.5)
    text(x+0.16*side,(y0+y1)/2,label,15,fill="#333",rot=-90)

mode = sys.argv[1]  # 'layout' or 'luz'
title = "PLANTA-BAIXA DE LAYOUT — loja de moda feminina, Canindé (CE)" if mode=="layout" else "PLANTA DE ILUMINAÇÃO E CLIMATIZAÇÃO — loja de moda feminina, Canindé (CE)"
add('<?xml version="1.0" encoding="UTF-8"?>')
add('<svg xmlns="http://www.w3.org/2000/svg" width="320mm" height="640mm" viewBox="0 0 1600 3200">')
add('<rect x="0" y="0" width="1600" height="3200" fill="#ffffff"/>')
add(f'<text x="40" y="60" font-size="30" font-weight="bold" font-family="Arial" fill="#222">{title}</text>')
add('<text x="40" y="100" font-size="18" font-family="Arial" fill="#444">Escala 1:50 quando impresso em 320 × 640 mm (1 unidade do desenho = 1 cm real). Cotas em metros. Agente 2 · Design · 10/12/2026 · versão 1</text>')
add('<text x="40" y="130" font-size="18" font-family="Arial" fill="#a33">[PREMISSA] porta 0,30–2,70 m e pilastra 2,70–3,00 m medidas sobre o desenho do dono; conferir em obra antes de encomendar marcenaria.</text>')

# ---------- zones (layout only)
if mode=="layout":
    zones = [
     (0,0,3,3,"#fde2e4","Z1 Descompressão"),
     (0,3,6,5.5,"#ffd6a5","Z2 Novidades"),
     (0,5.5,6,9.5,"#fdffb6","Z3 Casual e jeans"),
     (0,9.5,6,12.5,"#caffbf","Z4 Vestidos e conjuntos"),
     (0,12.5,6,14.5,"#9bf6ff","Z5 Plus size / modesta / trabalho"),
     (0,14.5,6,17.6,"#a0c4ff","Z6 Acessórios, caixa, promoção"),
     (0,17.6,6,23,"#e3d5ff","Z7 Provadores, estoque, WC"),
    ]
    for x0,y0,x1,y1,c,l in zones:
        rect(x0,y0,x1,y1,fill=c,stroke="none",op=0.45)
        text(-1.55,(y0+y1)/2,l,15,anchor="middle",fill="#444",weight="bold",rot=-90)
        line(-0.9,y0,0,y0,"#999",1,"6,4")
    rect(3,0,6,1.2,fill="#ffadad",stroke="none",op=0.5)

# ---------- walls
W=8
# left wall
line(0,0,0,23,"#000",W*2)
# right wall
line(6,0,6,26,"#000",W*2)
# back wall: 0..4.0 then WC
line(0,23,4.0,23,"#000",W*2)
# WC walls
line(4.0,23,4.0,26,"#000",W*2); line(4.0,26,6,26,"#000",W*2)
# back wall segment under WC with door gap 4.45-5.15
line(4.0,23,4.45,23,"#000",W); line(5.15,23,6,23,"#000",W)
add(f'<path d="M {X(4.45)} {Y(23)} A 70 70 0 0 0 {X(5.15)} {Y(23.7)}" fill="none" stroke="#555" stroke-width="1.5"/>')
line(5.15,23,5.15,23.7,"#555",1.5)
text(5.0,24.8,"WC 2,00 × 3,00",16,weight="bold")
text(5.0,24.4,"porta atual ≈0,70",13,fill="#a33")
text(5.0,24.1,"ampliar p/ 0,80 livre",13,fill="#a33")
# façade
line(0,0,0.30,0,"#000",W*2)
rect(2.70,0,3.00,0.35,fill="#000",stroke="#000",sw=1)   # pilastra
text(2.85,-0.55,"pilastra",13); 
# door 0.30-2.70
line(0.30,0,2.70,0,"#6a9fd8",4,"12,6")
text(1.5,-0.30,"PORTA 2,40 (vidro)",15,weight="bold",fill="#2a5d9f")
# front room
line(3,0,6,0,"#2a8fbd",10)  # glass façade proposed
text(4.5,-0.30,"VIDRO DA VITRINE 3,00 [depende de engenheiro]",13,fill="#2a8fbd",weight="bold")
line(3,0,3,3,"#000",W*2); line(3,3,4.9,3,"#000",W*2); line(5.7,3,6,3,"#000",W*2)
add(f'<path d="M {X(4.9)} {Y(3)} A 80 80 0 0 1 {X(5.7)} {Y(2.2)}" fill="none" stroke="#555" stroke-width="1.5"/>')
line(4.9,3,4.9,2.2,"#555",1.5)
# vitrine/apoio divider
line(3,1.25,6,1.25,"#888",5)
line(3.1,1.25,3.8,1.25,"#fff",6)  # passagem
if mode=="layout":
    rect(3.05,0.05,5.95,1.15,fill="#ffffff",stroke="#c55",sw=2,op=0.6)
    text(4.5,1.0,"VITRINE 3,00 × 1,20 — tablado h 0,30",13,weight="bold",fill="#a33")
    for cx in (3.7,4.5,5.3): circ(cx,0.55,0.22,fill="#f4c2c2",stroke="#a33")
    text(4.5,0.25,"3 manequins (1 plus size)",12,fill="#a33")
    text(4.5,2.35,"APOIO DA EQUIPE 3,00 × 1,70",14,weight="bold")
    text(4.5,2.05,"armário, mesa, embalagens,",12); text(4.5,1.8,"material de vitrine",12)
    text(3.45,1.4,"passagem",11,fill="#666")

# ---------- interior partitions (drywall)
DW="#7a7a7a"
# estoque front y=17.6, x0..1.9 ; estoque east wall x=1.9 17.6..23
line(0,17.6,1.9,17.6,DW,10); line(1.9,17.6,1.9,23,DW,10)
# provadores block x1.9-3.2 y19.4-23, P4 x1.9-3.7 y17.6-19.4
line(1.9,17.6,3.8,17.6,DW,8); line(3.8,17.6,3.8,17.85,DW,8); line(3.8,18.85,3.8,19.5,DW,8)
line(1.9,19.5,3.8,19.5,DW,8)
for yy in (20.67,21.83): line(1.9,yy,3.2,yy,DW,6)
# estoque door on front wall x 0.95-1.75
line(0.95,17.6,1.75,17.6,"#fff",12)
add(f'<path d="M {X(0.95)} {Y(17.6)} A 80 80 0 0 1 {X(1.75)} {Y(18.4)}" fill="none" stroke="#555" stroke-width="1.5"/>')
line(0.95,17.6,0.95,18.4,"#555",1.5)

if mode=="layout":
    # curtains
    for y0,y1 in ((19.6,20.57),(20.77,21.73),(21.93,22.9)):
        line(3.2,y0,3.2,y1,"#c0507a",4,"6,3")
    line(3.8,17.85,3.8,18.85,"#c0507a",5,"6,3")
    text(2.55,20.1,"P1",16,weight="bold"); text(2.55,21.25,"P2",16,weight="bold"); text(2.55,22.4,"P3",16,weight="bold")
    text(2.55,19.8,"int. 1,07×1,25",10)
    text(2.85,18.75,"P4 ACESSÍVEL",14,weight="bold",fill="#7a1f4a"); text(2.85,18.45,"int. 1,80 × 1,80",12)
    circ(2.85,18.55,0.75,stroke="#2b9348",dash="8,5",sw=1.5)
    text(0.95,20.6,"ESTOQUE",17,weight="bold"); text(0.95,20.25,"1,90 × 5,40",12); text(0.95,20.0,"≈10 m²",12)
    for i in range(5):
        y0=17.8+i*1.0
        rect(0.02,y0,0.42,y0+0.92,fill="#d9d9d9",stroke="#555",sw=1)
    text(0.22,22.85,"",10)
    rect(1.3,18.55,1.85,20.05,fill="#eee",stroke="#555",sw=1); text(1.57,19.3,"arara",10,rot=-90)
    rect(1.3,21.5,1.85,22.9,fill="#eee",stroke="#555",sw=1); text(1.57,22.2,"bancada",10,rot=-90)
    text(0.22,21.0,"5 estantes aço 0,92×0,40",10,rot=-90)
    # focal mirror on P4 front face (faces salão)
    rect(2.35,17.48,3.35,17.6,fill="#bfe3ff",stroke="#2a5d9f",sw=2)
    text(2.85,17.25,"ESPELHO FOCAL 1,00×2,00 + neon",12,weight="bold",fill="#2a5d9f")
    text(2.8,17.0,"parede de destaque em cor forte (estoque + P4)",11,fill="#7a1f4a",weight="bold")
    # lounge
    circ(5.7,19.0,0.22,fill="#f7d6e0",stroke="#c0507a"); circ(5.7,20.0,0.22,fill="#f7d6e0",stroke="#c0507a")
    text(5.0,19.5,"espera: 2 puffs",12,fill="#7a1f4a")
    circ(4.9,22.1,0.75,stroke="#2b9348",dash="8,5",sw=1.5); text(4.9,22.1,"giro Ø1,50",12,fill="#2b9348")
    # ---- walls displays
    def wallseg(side,y0,y1,label,col="#f2c6d0"):
        if side=="L": rect(0,y0,0.12,y1,fill="#b5838d",stroke="none"); rect(0.12,y0,0.55,y1,fill=col,stroke="#b5838d",sw=1,dash="5,4",op=0.8); text(0.34,(y0+y1)/2,label,12,rot=-90)
        else: rect(5.88,y0,6,y1,fill="#b5838d",stroke="none"); rect(5.45,y0,5.88,y1,fill=col,stroke="#b5838d",sw=1,dash="5,4",op=0.8); text(5.66,(y0+y1)/2,label,12,rot=90)
    wallseg("L",3.0,5.5,"Novidades / tendência 2,5 m")
    wallseg("L",5.5,9.5,"Blusas e regatas 4,0 m (2 alturas)")
    wallseg("L",9.5,12.5,"Vestidos 3,0 m")
    wallseg("L",12.5,15.5,"PLUS SIZE 3,0 m")
    wallseg("L",15.5,17.5,"Moda modesta 2,0 m")
    wallseg("R",3.0,5.5,"Novidades 2,5 m")
    wallseg("R",5.5,8.5,"Jeans e calças 3,0 m")
    wallseg("R",8.5,10.0,"Shorts e saias 1,5")
    wallseg("R",10.0,12.0,"Conjuntos casuais 2,0")
    wallseg("R",12.0,13.8,"Alfaiataria 1,8")
    rect(5.6,13.8,6,14.5,fill="#ffe8a3",stroke="#a67c00",sw=1.5); text(5.8,14.15,"nichos",11,rot=90)
    text(5.25,14.15,"ACESSÓRIOS",11,rot=90,weight="bold")
    wallseg("R",16.6,18.4,"PROMO 1,8 m","#ffb3b3")
    # caixa
    rect(4.65,14.5,5.2,16.5,fill="#d4a373",stroke="#6b4423",sw=2)
    rect(4.65,14.5,5.2,15.4,fill="#e9c46a",stroke="#6b4423",sw=1)
    text(4.92,15.95,"CAIXA",13,weight="bold",rot=90); text(4.92,14.95,"h 0,80",10,rot=90)
    text(5.6,15.5,"atendente",11,rot=90)
    # left entrance
    rect(0,0.6,0.08,2.2,fill="#bfe3ff",stroke="#2a5d9f",sw=1); text(0.3,1.4,"espelho + logo",11,rot=-90)
    # central islands
    circ(3.0,3.6,0.45,fill="#ffe0e9",stroke="#c0507a"); circ(2.82,3.6,0.18,fill="#f4c2c2",stroke="#a33",sw=1); circ(3.18,3.6,0.18,fill="#f4c2c2",stroke="#a33",sw=1)
    text(3.0,4.18,"",10); text(3.9,3.6,"2 manequins",11,anchor="start")
    rect(2.6,4.6,3.4,6.0,fill="#e9d8a6",stroke="#6b4423",sw=2); text(3.0,5.3,"MESA 1 novidades",11,rot=-90)
    rect(2.6,7.0,3.4,8.4,fill="#e9d8a6",stroke="#6b4423",sw=2); text(3.0,7.7,"MESA 2 jeans",11,rot=-90)
    rect(2.52,9.2,3.48,10.4,fill="#eeeeee",stroke="#555",sw=2); line(2.75,9.25,2.75,10.35,"#555",3); line(3.25,9.25,3.25,10.35,"#555",3); text(3.0,9.8,"arara dupla",10,rot=-90)
    circ(3.0,11.05,0.3,fill="#f4c2c2",stroke="#a33"); text(3.6,11.05,"manequim",11,anchor="start")
    rect(2.52,11.7,3.48,12.9,fill="#eeeeee",stroke="#555",sw=2); line(2.75,11.75,2.75,12.85,"#555",3); line(3.25,11.75,3.25,12.85,"#555",3); text(3.0,12.3,"arara plus/mod.",10,rot=-90)
    circ(3.0,13.6,0.3,fill="#f4c2c2",stroke="#a33"); text(3.6,13.6,"manequim plus",11,anchor="start")
    circ(3.0,15.25,0.45,fill="#ffb3b3",stroke="#c00"); text(3.0,15.25,"GIRATÓRIA",10,weight="bold"); text(3.0,15.05,"promo",10)
    # circulation
    for xx in (1.55,4.45):
        line(xx,1.0 if xx<3 else 3.3,xx,16.8,"#2b9348",3,"18,10")
    line(1.55,16.8,4.4,17.2,"#2b9348",3,"18,10"); line(4.4,17.2,4.6,21.4,"#2b9348",3,"18,10")
    add(f'<polygon points="{X(4.6)-10},{Y(21.4)+0} {X(4.6)+10},{Y(21.4)} {X(4.6)},{Y(21.4)-22}" fill="#2b9348"/>')
    text(1.55,7.0,"",10)
    # aisle dims
    dimh(0.55,2.52,8.9,"2,00 livre")
    dimh(3.48,5.45,10.9,"2,00 livre")
    dimh(0.55,2.55,15.6,"",0); text(1.55,15.75,"2,00 livre",13)
    dimh(3.8,5.45,18.0,"1,65")
    dimh(0,3.0,2.7,"3,00 livre (entrada)")
    text(1.55,12.0,"ROTA ACESSÍVEL",13,fill="#2b9348",weight="bold",rot=-90)
    text(4.45,7.2,"CORREDOR PRINCIPAL ≥1,50",13,fill="#2b9348",weight="bold",rot=-90)
else:
    # lighting layer
    # general linear luminaires on central axis
    ys=[3.6+i*1.4 for i in range(10)]
    for y in ys:
        rect(2.95,y,3.05,y+1.2,fill="#fff3b0",stroke="#c9a400",sw=2)
    rect(4.55,19.0,4.65,20.2,fill="#fff3b0",stroke="#c9a400",sw=2); rect(4.55,20.6,4.65,21.8,fill="#fff3b0",stroke="#c9a400",sw=2)
    text(3.35,9.0,"10 luminárias lineares LED 1,20 m 36 W 4000 K (eixo central) + 2 no hall dos provadores",12,anchor="start",rot=-90)
    # tracks
    for xx in (1.2,4.8):
        line(xx,3.4,xx,17.3,"#d97706",5)
        n=0; y=3.8
        while y<17.2:
            circ(xx,y,0.08,fill="#f59e0b",stroke="#92400e",sw=1); y+=0.95; n+=1
    text(1.0,10.5,"trilho 14 m + 15 spots 12 W 4000 K",12,rot=-90,fill="#92400e")
    text(5.0,10.5,"trilho 14 m + 15 spots 12 W 4000 K",12,rot=90,fill="#92400e")
    # vitrine track
    line(3.2,0.95,5.8,0.95,"#d97706",5)
    for cx in (3.5,4.2,4.8,5.5): circ(cx,0.95,0.09,fill="#ef4444",stroke="#7f1d1d",sw=1)
    text(4.5,0.6,"VITRINE: trilho 3 m + 4 spots 20 W IRC≥90 + timer",12,fill="#7f1d1d",weight="bold")
    # focal
    for cx in (2.4,2.8,3.2): circ(cx,16.9,0.09,fill="#ef4444",stroke="#7f1d1d",sw=1)
    text(2.8,16.55,"3 spots 20 W na parede focal",12,fill="#7f1d1d")
    # provadores
    for (cx,cy) in ((2.55,20.1),(2.55,21.25),(2.55,22.4),(2.85,18.55)):
        circ(cx,cy,0.14,fill="#bae6fd",stroke="#0369a1",sw=2)
    text(2.6,23.25,"provadores: plafon 18 W + perfil LED frontal, 4000 K IRC≥90",11,fill="#0369a1")
    for (cx,cy) in ((0.95,19.0),(0.95,21.5),(4.5,2.1),(5.0,25.4)):
        rect(cx-0.3,cy-0.05,cx+0.3,cy+0.05,fill="#e5e7eb",stroke="#555",sw=1)
    text(0.95,20.3,"estoque 2× 18 W",11)
    # AC
    rect(3.4,3.03,4.5,3.23,fill="#cde",stroke="#036",sw=2); text(3.95,3.45,"AC-1 24.000 BTU h 2,60 → sopra p/ o fundo",12,fill="#036",weight="bold")
    add(f'<polygon points="{X(3.95)-25},{Y(3.7)} {X(3.95)+25},{Y(3.7)} {X(3.95)},{Y(4.5)}" fill="#7fb3d5"/>')
    rect(0.2,17.45,1.3,17.6,fill="#cde",stroke="#036",sw=2); text(0.95,16.95,"AC-2 24.000 BTU h 2,60 → sopra p/ a frente",12,fill="#036",weight="bold")
    add(f'<polygon points="{X(0.75)-25},{Y(16.6)} {X(0.75)+25},{Y(16.6)} {X(0.75)},{Y(15.8)}" fill="#7fb3d5"/>')
    text(0.75,22.2,"dreno + linha até",11,fill="#036"); text(0.75,21.95,"parede do fundo",11,fill="#036")
    # facade
    rect(0,-0.75,6,-0.55,fill="#f0c",stroke="#606",sw=1,op=0.4); text(3.0,-0.95,"FACHADA: letreiro ACM 6,00 × 1,00 com letra-caixa LED + placa bandeira + 2 arandelas (timer até 22h)",13,fill="#606",weight="bold")

# ---------- overall dims
dimh(0,6,-1.35,"6,00")
dimh(0.30,2.70,-1.0 if mode=="layout" else -1.15,"2,40") if mode=="layout" else None
dimh(3,6,-0.7 if mode=="layout" else -1.6,"3,00") if mode=="layout" else None
dimv(0,23,-0.6,"23,00")
dimv(23,26,6.6,"3,00",side=1)
dimv(0,3,6.6,"3,00",side=1)
if mode=="layout":
    dimv(17.6,23,6.6,"5,40",side=1)
    dimv(3,17.6,6.6,"14,60 de exposição",side=1)
text(3.0,-1.9,"↑ RUA / CALÇADA — entrada principal",18,weight="bold")

# ---------- legend
lx=1020; ly=300
add(f'<rect x="{lx-20}" y="{ly-40}" width="580" height="{1250 if mode=="layout" else 900}" fill="#fafafa" stroke="#999"/>')
def leg(i,col,txt,kind="rect"):
    y=ly+i*42
    if kind=="rect": add(f'<rect x="{lx}" y="{y-12}" width="40" height="24" fill="{col}" stroke="#555"/>')
    elif kind=="dash": add(f'<line x1="{lx}" y1="{y}" x2="{lx+40}" y2="{y}" stroke="{col}" stroke-width="4" stroke-dasharray="10,6"/>')
    elif kind=="circ": add(f'<circle cx="{lx+20}" cy="{y}" r="12" fill="{col}" stroke="#555"/>')
    add(f'<text x="{lx+55}" y="{y+6}" font-size="17" font-family="Arial" fill="#222">{txt}</text>')
add(f'<text x="{lx}" y="{ly-10}" font-size="22" font-weight="bold" font-family="Arial">LEGENDA</text>')
if mode=="layout":
    items=[("#000","Parede existente (não mexer)","rect"),("#7a7a7a","Drywall novo (estoque e provadores)","rect"),
    ("#2a8fbd","Vidro proposto na vitrine (engenheiro)","rect"),("#f2c6d0","Exposição de parede (canaletado/cremalheira, prof. 0,55)","rect"),
    ("#e9d8a6","Mesas-ilha MDF 1,40 × 0,80","rect"),("#eeeeee","Arara de chão dupla 1,20 m","rect"),("#f4c2c2","Manequim","circ"),
    ("#ffb3b3","Promoção (arara giratória e parede)","rect"),("#d4a373","Balcão de caixa (trecho baixo h 0,80)","rect"),
    ("#c0507a","Cortina de provador","dash"),("#2b9348","Circulação / rota acessível / giro Ø1,50","dash"),
    ("#bfe3ff","Espelho","rect"),("#d9d9d9","Estante de aço","rect")]
    for i,(c,t,k) in enumerate(items): leg(i+1,c,t,k)
    y0=ly+15*42
    notes=["ZONAS (frente → fundo):","Z1 0–3 m descompressão (sem produto)","Z2 3–5,5 m novidades","Z3 5,5–9,5 m casual e jeans",
    "Z4 9,5–12,5 m vestidos e conjuntos","Z5 12,5–14,5 m plus size, modesta, alfaiataria","Z6 14,5–17,6 m acessórios, caixa, promoção",
    "Z7 17,6–23 m provadores, estoque, WC","","Vitrine: cômodo da frente, 3,00 × 1,20;","resto do cômodo = apoio da equipe.","",
    "Corredores laterais: ~2,00 m livres; o","mínimo exigido no projeto é 1,50 m.","Ilhas centrais com 0,96 m de largura e","altura máxima de 1,40 m (visão do caixa até a porta)."]
    for i,n in enumerate(notes):
        add(f'<text x="{lx}" y="{y0+i*30}" font-size="16" font-family="Arial" fill="#333" font-weight="{"bold" if n.endswith(":") else "normal"}">{n}</text>')
else:
    items=[("#fff3b0","Luminária linear LED 1,20 m 36 W 4000 K","rect"),("#d97706","Trilho eletrificado","dash"),
    ("#f59e0b","Spot de trilho 12 W 4000 K, facho 24–36°","circ"),("#ef4444","Spot 20 W de destaque, IRC ≥ 90","circ"),
    ("#bae6fd","Plafon de provador 18 W, 4000 K, IRC ≥ 90","circ"),("#e5e7eb","Plafon/tubular de apoio 18 W","rect"),("#cde","Split hi-wall 24.000 BTU","rect")]
    for i,(c,t,k) in enumerate(items): leg(i+1,c,t,k)
    y0=ly+9*42
    notes=["CIRCUITOS SUGERIDOS (eletricista confirma):","C1 luz geral · C2 trilho esquerdo · C3 trilho direito",
    "C4 vitrine + fachada (timer até 22h) · C5 provadores/estoque","C6 AC-1 · C7 AC-2 (220 V, disjuntor próprio)","",
    "Potência de luz interna ≈ 1,2 kW; fachada e vitrine ≈ 0,2 kW.","Trilhos a 1,20 m das paredes: o spot bate a ~30°","na arara, sem ofuscar a cliente.",
    "","[PREMISSA] pé-direito ≥ 2,80 m e forro que","aguente fixação (se for PVC, fixar na estrutura)."]
    for i,n in enumerate(notes):
        add(f'<text x="{lx}" y="{y0+i*30}" font-size="16" font-family="Arial" fill="#333" font-weight="{"bold" if n.endswith(":") else "normal"}">{n}</text>')
# scale bar
sx=1020; sy=3080
for i in range(5):
    add(f'<rect x="{sx+i*100}" y="{sy}" width="100" height="16" fill="{"#000" if i%2==0 else "#fff"}" stroke="#000"/>')
    add(f'<text x="{sx+i*100}" y="{sy+40}" font-size="16" font-family="Arial">{i}</text>')
add(f'<text x="{sx+500}" y="{sy+40}" font-size="16" font-family="Arial">5 m</text>')
add(f'<text x="{sx}" y="{sy-15}" font-size="16" font-family="Arial">Escala gráfica (1:50 no papel 320 × 640 mm)</text>')
add('</svg>')
print("\n".join(out))
