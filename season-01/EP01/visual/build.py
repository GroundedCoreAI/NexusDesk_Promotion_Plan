"""EP01. Hand-set, editable SVG infographics. Coordinates in half-size pixels."""
from pathlib import Path
from html import escape
import subprocess as sp
import math
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parent
out=root
out.mkdir(exist_ok=True)
ink='#102040';blue='#154FE6';sun='#FFB451';red='#BF491C';paper='#F5F7FC';white='#FFFFFF';pale='#DFE9FF';muted='#465977';orange='#FF712D'
fonts={}
for weight,style in [(400,'Regular'),(700,'Bold')]:
    name,idx=sp.check_output(['fc-match','-f','%{file}|%{index}','Noto Sans CJK SC:style='+style],text=True).split('|')
    f=TTFont(name,fontNumber=int(idx))
    fonts[weight]=(f.getBestCmap(),f['hmtx'],f['head'].unitsPerEm)
def rect(x,y,w,h,fill,r=0):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
def dot(x,y,r,fill):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>')
def path(d,c,w=2,alpha=1):
    svg.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{alpha}"/>')
def text(x,y,s,size,color=None,align='start',weight=700,limit=636):
    c,m,u=fonts[weight]
    measured=sum(m[c[ord(i)]][0] for i in s)/u
    size=min(size,int(limit/measured))
    left=x-measured*size*{'start':0,'middle':.5,'end':1}[align]
    assert left>=26 and left+size*measured<=694 and size>=18,(s,size,left)
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color or fg}" font-family="Noto Sans CJK SC" font-weight="{weight}" text-anchor="{align}">{escape(s)}</text>')
def mid(x,y,s,z,c=None,limit=630):
    text(x,y,s,z,c,'middle',700,limit)
def note(x,y,s,z=30,c=None):
    text(x,y,s,z,c,'start',400,674-x)
def pill(x,y,w,h,s,bg,tc,z=32):
    rect(x,y,w,h,bg,12)
    mid(x+w/2,y+h/2+z*.35,s,z,tc,w-10)
def arrow(x,y,X,Y,color=blue,w=4):
    a=math.atan2(Y-y,X-x)
    path(f'M{x} {y} L{X} {Y}',color,w)
    for d in [-.65,.65]:path(f'M{X} {Y} l{-12*math.cos(a+d)} {-12*math.sin(a+d)}',color,w)
fg=ink
def art(k,x,y,w):
    col,row=k%3,k//3
    svg.append(f'<clipPath id="c{k}"><rect x="{x}" y="{y}" width="{w}" height="{w}"/></clipPath><image xlink:href="art.jpg" x="{x-w*col}" y="{y-w*row}" width="{3*w}" height="{3*w}" clip-path="url(#c{k})"/>')
def page(n,tag,title='',conclusion=''):
    global svg
    svg=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1440" height="1920" viewBox="0 0 720 960">']
    rect(0,0,720,960,white)
    rect(44,43,29,29,blue,8);dot(68,47,6,orange)
    text(87,67,'AI 创业实验室',24)
    text(674,67,'图解 AI     /     EP 01',22,muted,'end')
    rect(44,94,632,2,'#dbe3f4')
    text(44,151,tag,26,blue)
    if title:text(41,231,title,58)
    if conclusion:
        rect(40,762,640,103,'#edf3ff',20)
        rect(40,790,7,46,blue,3)
        mid(364,826,conclusion,35,ink,590)
    text(46,924,'NexusDesk',23)
    for i in range(8):rect(254+27*i,912,21,6,orange if i==n-1 else '#ccd8ed',3)
    text(674,924,f'0{n}  /  08',22,fg,'end')
def save(n):
    f=out/f'{n:02}.svg'
    f.write_text('\n'.join(svg)+'</svg>')
    data=sp.check_output(['inkscape',str(f),'--export-type=png','--export-filename=-'])
    sp.run(['convert','png:-','-sampling-factor','4:4:4','-quality','93',str(f.with_suffix('.jpg'))],input=data,check=True)
page(1,'大语言模型    /    8 张图看懂 AI')
text(41,257,'大模型怎么',86)
text(41,359,'写出一句话？',91,blue)
art(0,42,395,454)
pill(469,449,183,92,'苹果',pale,ink,43)
arrow(560,558,560,611,orange,5)
pill(469,632,183,92,'甜？',blue,white,47)
save(1)
page(2,'预测','你会接哪个字？','同一句话，可以有多种接法。')
mid(360,321,'我咬了一口苹果，味道很 ___',41)
art(1,153,343,318)
for y,s in [(380,'甜'),(505,'酸'),(630,'怪')]:
    path(f'M420 502 Q470 {y} 507 {y}',blue,3)
    pill(502,y-41,111,82,s,pale,blue,41)
save(2)
page(3,'分词    /    Token','一句话，切成几块？','每一块叫一个 Token，都有编号。')
art(2,225,255,270)
x=59
for s,num,w in zip(['我','咬','了','一口','苹果','，','味道','很'],[12,58,19,72,36,8,47,25],[55,55,55,86,88,49,86,55]):
    hit=num==36
    pill(x,526,w,65,s,blue if hit else pale,white if hit else ink,33)
    arrow(x+w/2,605,x+w/2,626,blue if hit else muted,3)
    mid(x+w/2,674,str(num),35,blue if hit else ink)
    x+=w+9
mid(360,727,'切分和编号仅为示例',24,muted)
save(3)
page(4,'词嵌入    /    Embedding','编号 36 有什么用？','用编号查出一组数，叫作向量。')
art(3,34,291,301)
pill(353,293,292,73,'苹果  →  36',pale,blue,36)
for i,(s,v) in enumerate([('35','0.1   0.7   −0.2'),('36','0.8  −0.3    0.5'),('37','−0.6   0.2    0.4')]):
    y=441+72*i
    if i==1:rect(332,y-44,342,64,blue,12)
    mid(377,y,s,29,white if i==1 else muted)
    for x,value in zip([457,541,625],v.split()):mid(x,y,value,28,white if i==1 else muted)
arrow(309,502,327,502,orange,4)
mid(360,672,'苹果   →   [ 0.8,  −0.3,  0.5 ]',40,blue)
mid(360,725,'三维向量示例',24,muted)
save(4)
page(5,'自注意力    /    Attention','哪个「苹果」？','看前文，才知道「苹果」指什么。')
for x,k,t,b in [(186,4,'我咬了一口','水果'),(534,5,'我投资了','公司')]:
    mid(x,319,t,34)
    mid(x,378,'苹果',43,blue)
    arrow(x,397,x,433,orange,4)
    art(k,x-114,442,228)
    mid(x,720,b,37)
rect(359,289,2,431,pale)
save(5)
page(6,'采样    /    Sampling','为什么接了「甜」？','「甜」概率最高，也可能抽到「酸」。')
mid(360,315,'我咬了一口苹果，味道很 ___',39)
art(6,29,353,271)
for i,(s,p) in enumerate([('甜',60),('酸',25),('怪',5),('其他',10)]):
    y=398+i*67
    text(302,y+9,s,28)
    rect(374,y-15,191,23,pale,6)
    rect(374,y-15,191*p/100,23,blue if not i else '#6992e5',6)
    text(662,y+9,str(p)+'%',28,blue if not i else ink,'end')
mid(360,698,'概率示意 · 按概率随机抽取',26,muted)
save(6)
page(7,'模型训练    /    Training','AI 怎么学接话？','训练时反复对照原文，调整参数。')
art(7,193,250,310)
mid(360,615,'…味道很 ___     原文「甜」',37)
for i,s in enumerate(['预测','比对原文','调参数']):
    x=50+220*i
    pill(x,658,176,71,s,blue if i==2 else pale,white if i==2 else blue,33)
    if i<2:arrow(x+183,694,x+212,694,orange,4)
save(7)
page(8,'自回归生成    /    Generation','接完一个，再接一个','能写出「甜」，不代表尝过苹果。')
art(8,200,230,320)
for i,(s,t) in enumerate([('…味道很','甜'),('…味道很甜','。'),('…味道很甜。','结束信号')]):
    y=559+73*i
    text(92,y,s,34)
    arrow(351,y-12,411,y-12)
    pill(442,y-44,187,61,t,pale,blue,33)
save(8)
sp.run(['montage','-define','jpeg:size=520x700',*sorted(out.glob('0?.jpg')),'-tile','4x2','-geometry','390x520+5+5','-background','#e3ebf7',str(out/'preview.jpg')],check=True)
