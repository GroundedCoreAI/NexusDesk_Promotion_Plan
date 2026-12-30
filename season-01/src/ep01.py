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
def pill(x,y,w,h,s,bg,tc,z=32):
    rect(x,y,w,h,bg,12)
    mid(x+w/2,y+h/2+z*.35,s,z,tc,w-10)
def arrow(x,y,X,Y,color=blue,w=4):
    a=math.atan2(Y-y,X-x)
    path(f'M{x} {y} L{X} {Y}',color,w)
    for d in [-.65,.65]:path(f'M{X} {Y} l{-12*math.cos(a+d)} {-12*math.sin(a+d)}',color,w)
def page(n,tag,heading='',desc='',dark=False):
    global svg,fg,acc,sub
    fg,acc,sub=(white,sun,'#c8d8ff') if dark else (ink,blue,muted)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1920" viewBox="0 0 720 960">']
    rect(0,0,720,960,ink if dark else paper)
    rect(46,39,28,28,acc,7);dot(68,44,5,orange)
    text(88,62,'AI 创业实验室',23)
    text(674,61,'图解 AI    /    EP 01',22,fg,'end')
    rect(46,88,628,2,'#425677' if dark else '#ccd5e6')
    text(46,144,tag,26,acc)
    if heading:text(43,224,heading,54)
    if desc:note(46,288,desc,33,ink)
    rect(46,874,628,2,'#425677' if dark else '#ccd5e6')
    text(46,924,'NexusDesk',23)
    for i in range(8):rect(254+27*i,912,21,6,orange if i==n-1 else '#778eb6' if dark else '#becde9',3)
    text(674,924,f'0{n}  /  08',22,fg,'end')
def save(n):
    f=out/f'{n:02}.svg'
    f.write_text('\n'.join(svg)+'</svg>')
    data=sp.check_output(['inkscape',str(f),'--export-type=png','--export-filename=-'])
    sp.run(['convert','png:-','-sampling-factor','4:4:4','-quality','94',str(f.with_suffix('.jpg'))],input=data,check=True)
def end(a,b):
    rect(46,722,7,114,orange,3)
    text(72,767,a,36,fg,limit=595)
    note(72,823,b,33,ink)
def make():
    page(1,'大语言模型    /    LLM',dark=True)
    text(41,257,'大模型到底',91)
    text(41,369,'怎么写出一句话？',81,sun)
    note(47,444,'从「苹果」到「甜」，中间发生了什么？',31)
    for x in range(50,675,24):
        for y in range(493,800,24):dot(x,y,1.35,'#2b446e')
    for i in range(25):
        t=i/24
        path(f'M 162 {630+t*28} C 295 {252+t*733} 390 {1000-t*728} 550 {633+t*27}',('#68B4FF' if i%3 else '#336aff') if i<19 else '#ffb450',2.6,.93)
    for i in range(5):
        x=248+52*i
        for j in range(5):
            y=546+j*48+12*(i%2)
            dot(x,y,4 if j%2 else 6,white if (i+j)%3==0 else '#6092ff')
    pill(46,586,130,113,'苹果',white,ink,46)
    pill(544,586,130,113,'甜',sun,ink,65)
    mid(360,837,'8 张图看懂 AI 如何一步步生成文字',29,white)
    save(1)
    page(2,'接着写    /    PREDICTION','你会接哪个字？','先别看选项，在心里补上最后一个字。')
    rect(46,331,628,246,white,24)
    text(80,420,'我咬了一口苹果，',54)
    text(80,523,'味道很',54)
    pill(256,450,89,90,'？',pale,blue,53)
    for i,t in enumerate(['甜','酸','怪']):
        pill(46+i*217,609,194,79,t,pale,blue,43)
    end('这三个字，读起来都通顺。','模型怎么给这些接法打分？先看它怎么读题。')
    save(2)
    page(3,'分词    /    TOKENIZATION','一句话怎么变成数字？','分词器先切开文字，再为每一块查编号。')
    rect(46,331,628,344,white,24)
    mid(360,401,'我咬了一口苹果，味道很',43)
    x=62
    for s,num,w in zip(['我','咬','了','一口','苹果','，','味道','很'],[12,58,19,72,36,8,47,25],[55,55,55,86,88,49,86,55]):
        hit=num==36
        pill(x,444,w,67,s,blue if hit else pale,white if hit else ink,32)
        arrow(x+w/2,526,x+w/2,553,blue if hit else muted,3)
        mid(x+w/2,603,str(num),34,blue if hit else ink)
        x+=w+8
    mid(360,652,'切分和编号为示例，不同模型可能不同',25,muted)
    end('每一块叫一个 Token。','它可以是一个字、几个字，或一个字的一部分。')
    save(3)
    page(4,'词嵌入    /    EMBEDDING','编号 36 有什么用？','用「苹果」的编号，查出它对应的一组数。')
    rect(46,331,628,351,white,22)
    mid(140,386,'编号',27,muted)
    mid(440,386,'向量（简化示例）',27,muted)
    rect(227,362,2,285,'#d5def1')
    for i,(s,v) in enumerate([('35','[  0.1,    0.7,   −0.2  ]'),('36','[  0.8,   −0.3,    0.5  ]'),('37','[ −0.6,   0.2,    0.4  ]')]):
        y=462+82*i
        if i==1:rect(64,y-51,592,76,blue,13)
        mid(140,y,s,37,white if i==1 else muted)
        mid(440,y,v,36,white if i==1 else muted)
    end('编号用来查找，向量用来计算。','同一个「苹果」，换个句子怎么就变了意思？')
    save(4)
    page(5,'自注意力    /    SELF-ATTENTION','同一个苹果，两种意思','两处「苹果」起初查到的是同一个向量。')
    for i,(b,c) in enumerate([('咬了一口','水果'),('投资了','公司')]):
        y=327+161*i
        rect(46,y,628,143,white,18)
        text(73,y+102,'我',36)
        pill(121,y+52,160,69,b,pale,blue,34)
        pill(311,y+52,105,69,'苹果',ink,white,37)
        path(f'M201 {y+44} Q283 {y-14} 363 {y+44}',orange,4)
        arrow(443,y+86,507,y+86)
        text(538,y+100,c,39,blue)
    mid(360,673,'弧线表示语境线索，非实测权重',25,muted)
    text(46,742,'自注意力让前文影响「苹果」。',37)
    note(46,796,'模型按不同权重汇总「咬」「投资」等线索。',32)
    note(46,844,'经过多层计算，两处「苹果」的表示就不同了。',32)
    save(5)
    page(6,'生成下一块    /    DECODING','为什么这次选了「甜」？','模型给各种接法打分，再把分数转成概率。')
    rect(46,327,628,355,white,21)
    text(75,387,'我咬了一口苹果，味道很',36)
    for i,(label,val) in enumerate([('甜',60),('酸',25),('怪',5),('其他',10)]):
        y=437+53*i
        text(75,y+11,label,30)
        rect(160,y-14,369,26,'#e6edf8',6)
        rect(160,y-14,369*val/100,26,blue if not i else '#7fa6e7',6)
        text(643,y+11,str(val)+'%',31,blue if not i else ink,'end')
    mid(360,657,'示意概率，「其他」为剩余候选项之和',24,muted)
    text(46,743,'取最高项，选「甜」。',37)
    note(46,795,'按概率抽取，也可能选到「酸」。',33)
    note(46,844,'60% 说的是接法，不能证明苹果真的甜。',33)
    save(6)
    page(7,'模型训练    /    TRAINING','模型怎么学会接话？','训练时，原文就能提供题目和参考答案。')
    rect(46,329,628,186,white,18)
    text(75,382,'题目',27,muted)
    mid(566,382,'原文答案',27,blue)
    text(74,467,'我咬了一口苹果，味道很',37)
    pill(525,408,83,76,'甜',blue,white,44)
    path('M74 487 H482',orange,5)
    for i,t in enumerate(['看前文预测','对照原文','调整参数']):
        x=46+i*220
        pill(x,551,187,73,t,pale,blue,30)
        if i<2:arrow(x+191,587,x+213,587,blue,3)
    mid(360,681,'给「甜」的概率越低，这道题扣分越多。',29,muted)
    text(46,745,'训练时调参数，回答时通常固定参数。',36)
    note(46,798,'模型还能从例子里学到解题步骤，再用到',33)
    note(46,845,'新题上。至于答得对不对，仍然需要检验。',33)
    save(7)
    page(8,'自回归生成    /    GENERATION','接完一个，再接一个','每次选出的片段，都会变成下一轮的前文。')
    rect(46,327,628,347,white,22)
    text(81,386,'已有的文字',27,muted)
    mid(548,386,'这次选出',27,blue)
    for i,(s,t) in enumerate([('…味道很','甜'),('…味道很甜','。'),('…味道很甜。','结束信号')]):
        y=459+i*85
        text(79,y,s,37)
        arrow(353,y-12,425,y-12,blue,3)
        pill(461,y-46,175,65,t,blue if i==0 else pale,white if i==0 else ink,34)
    text(46,734,'切分编号 → 查向量 → 结合前文 → 选下一块',31,blue)
    note(46,790,'它能接出「甜」，可它没尝过这颗苹果。',34)
    text(46,844,'下一集    /    为什么 AI 会编出细节？',34)
    save(8)
    post=(root/'src/posts.txt').read_text().splitlines()[0].replace('|','\n\n')
    md='# EP01 ｜ 大模型到底怎么写出一句话？\n\n'+post+'\n\n图解 AI · NexusDesk 出品\n\n#AI创业实验室 #大语言模型 #AI科普 #NexusDesk\n\n---\n\n'
    md+='![第一期八张图总览](preview.jpg)\n\n'
    for i,line in enumerate((root/'src/cards.txt').read_text().split('\n\n')[0].splitlines(),1):
        parts=line.split('|')
        md+=f'## {i:02} ｜ '+parts[0]+(parts[1] if i==1 else '')+'\n\n'+parts[-1]+f'\n\n![第 {i} 张]({i:02}.jpg)\n\n'
    (out/'README.md').write_text(md+(root/'src/ep01-notes.md').read_text())
    sp.run(['montage','-define','jpeg:size=520x700',*sorted(out.glob('0?.jpg')),'-tile','4x2','-geometry','420x560+4+4',str(out/'preview.jpg')],check=True)
if __name__=='__main__':make()

