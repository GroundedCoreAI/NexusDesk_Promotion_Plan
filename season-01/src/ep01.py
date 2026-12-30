"""EP01. Hand-set, editable SVG infographics. Coordinates in half-size pixels."""
from pathlib import Path
from html import escape
import subprocess as sp
import math
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parents[1]
out=root/'EP01'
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
fg='#F6FBFF'
gold='#FFCA80'
ice='#89E4FF'
soft='#D9E7F3'
def page(n,tag,title,sub):
    global svg
    svg=[f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1440" height="2560" viewBox="0 0 720 1280">
    <defs><linearGradient id="shade" x1="0%" x2="0%" y1="0%" y2="100%">
    <stop stop-color="#000916" stop-opacity=".52"/><stop offset=".27" stop-color="#000916" stop-opacity="0"/>
    <stop offset=".55" stop-color="#000916" stop-opacity="0"/><stop offset=".70" stop-color="#000916" stop-opacity="{.17 if n==1 else .68}"/>
    <stop offset=".79" stop-color="#000916" stop-opacity=".92"/><stop offset="1" stop-color="#000916" stop-opacity="1"/>
    </linearGradient></defs>
    <image xlink:href="stills/{n:02}.jpg" width="720" height="1280" preserveAspectRatio="xMidYMid slice"/>
    <rect width="720" height="1280" fill="url(#shade)"/>''']
    text(46,81,tag,24,ice)
    text(672,81,'EP 01   /   0'+str(n),23,soft,'end')
    rect(46,105 if n==1 else 116,46,4,gold)
    if title:
        text(43,211,title,58)
        note(46,277,sub,32,soft)
    text(46,1214,'NexusDesk    /    AI 创业实验室',21,'#9EB5C9')
    text(672,1214,f'0{n}   /   08',21,'#9EB5C9','end')
def lines(items,start=973,gap=56):
    for i,s in enumerate(items):note(46,start+i*gap,s,34,fg)
def save(n):
    f=out/f'{n:02}.svg'
    f.write_text('\n'.join(svg)+'</svg>')
    data=sp.check_output(['inkscape',str(f),'--export-type=png','--export-filename=-'])
    sp.run(['convert','png:-','-sampling-factor','4:4:4','-quality','94',str(f.with_suffix('.jpg'))],input=data,check=True)
def make():
    page(1,'图解 AI    /    大语言模型','','')
    text(41,197,'大模型到底',73)
    text(41,286,'怎么写出一句话？',72,gold)
    text(46,1052,'从「苹果」到「甜」',47)
    note(46,1120,'8 张图，看懂 AI 如何一步步生成文字。',32,soft)
    save(1)
    page(2,'文字预测    /    PREDICTION','你会接哪个字？','我咬了一口苹果，味道很 ___ 。')
    text(45,912,'甜　　酸　　怪',56,gold)
    lines(['只读前半句，好几种接法都合理。','大模型也会给不同的接法打分。','它得先把这句话变成能计算的数字。'],994,61)
    save(2)
    page(3,'分词    /    TOKENIZATION','一句话先变成一串编号','分词器按规则切开文字，再查词表。')
    for i,(s,num,x) in enumerate(zip(['我','咬','了','一口','苹果','，','味道','很'],[12,58,19,72,36,8,47,25],[67,143,211,296,395,471,550,644])):
        c=gold if i==4 else fg
        mid(x,899,s,34,c)
        rect(x-21,917,42,2,gold if i==4 else '#638AA8')
        mid(x,966,str(num),31,gold if i==4 else ice)
    lines(['每一小块叫一个 Token。它可以是一个字、','几个字，也可以只是一个字的一部分。'],1035,52)
    note(46,1142,'切分和编号为示例，不同模型的结果可能不同。',25,soft)
    save(3)
    page(4,'词嵌入    /    EMBEDDING','编号 36 有什么用？','模型按编号查表，取出「苹果」对应的一组数。')
    text(46,891,'苹果   →   36   →   [ 0.8,  −0.3,  0.5 ]',37,gold)
    note(46,945,'向量简化为三个数，数值仅作示意。',25,soft)
    lines(['这组数叫向量，训练会调整它。','同一个模型里，同一个编号每次查到的','初始向量都一样。那它怎么分清词义？'],1010,57)
    save(4)
    page(5,'自注意力    /    SELF-ATTENTION','同一个苹果，两种意思','两句里的「苹果」起初查到同一组数。')
    text(46,924,'我咬了一口苹果',34,gold)
    text(674,924,'我投资了苹果',34,ice,'end')
    lines(['「咬」指向水果，「投资」指向公司。','Transformer 的自注意力机制会给前文','线索分配权重。经过多层计算，两处','「苹果」的向量就有了区别。'],980,53)
    save(5)
    page(6,'选择下一块    /    DECODING','为什么这次接了「甜」？','读到「很」时，模型结合前文给每种接法打分。')
    for i,(s,v) in enumerate([('甜',60),('酸',25),('怪',5),('其他',10)]):
        y=813+47*i
        text(46,y,s,29)
        rect(140,y-18,400,12,'#233E58')
        rect(140,y-18,4*v,12,gold if not i else ice)
        text(668,y,str(v)+'%',29,gold if not i else fg,'end')
    note(46,1002,'概率示意  /  「其他」为剩余候选项之和',23,soft)
    lines(['分数转成概率后，取最高项就选「甜」。','按概率抽取，也可能选到「酸」。','60% 说的是接法，不能证明苹果甜。'],1058,49)
    save(6)
    page(7,'模型训练    /    TRAINING','模型怎么学会接话？','训练时，原文就能提供练习题和参考答案。')
    text(44,938,'看前文预测  →  对照原文  →  调整参数',34,gold)
    lines(['原文写的是「甜」，模型给它的概率越低，','这道题就扣分越多。训练时反复调整参数，','回答时通常用学好的参数。模型还能从例子里','学到解题步骤，用在新题上，结果仍需检验。'],999,51)
    save(7)
    page(8,'自回归生成    /    GENERATION','接完一个，再接一个','每次选出的片段，都会变成下一轮的前文。')
    for i,(s,t) in enumerate([('…味道很','甜'),('…味道很甜','。'),('…味道很甜。','结束信号')]):
        y=833+i*61
        text(46,y,s,35)
        text(398,y,'→',37,ice)
        text(493,y,t,35,gold)
    text(46,1032,'切分编号 → 查向量 → 结合前文 → 选下一块',30,ice)
    note(46,1090,'你只说咬了一口。它能接出「甜」，却没尝过。',30)
    text(46,1153,'下一集    /    为什么 AI 会编出细节？',32,gold)
    save(8)
    post=(root/'src/posts.txt').read_text().splitlines()[0].replace('|','\n\n')
    md='# EP01 ｜ 大模型到底怎么写出一句话？\n\n'+post+'\n\n图解 AI · NexusDesk 出品 · 画面由 AI 生成\n\n#AI创业实验室 #大语言模型 #AI科普 #NexusDesk\n\n---\n\n'
    md+='[无字场景素材](stills/) · 9:16 竖屏 · 1440 × 2560 像素\n\n'
    md+='![第一期八张图总览](preview.jpg)\n\n'
    for i,line in enumerate((root/'src/cards.txt').read_text().split('\n\n')[0].splitlines(),1):
        parts=line.split('|')
        md+=f'## {i:02} ｜ '+parts[0]+(parts[1] if i==1 else '')+'\n\n'+parts[-1]+f'\n\n![第 {i} 张]({i:02}.jpg)\n\n'
    (out/'README.md').write_text(md+(root/'src/ep01-notes.md').read_text())
    sp.run(['montage','-define','jpeg:size=520x700',*sorted(out.glob('0?.jpg')),'-tile','4x2','-background','#071528','-geometry','360x640+4+4',str(out/'preview.jpg')],check=True)
if __name__=='__main__':make()
