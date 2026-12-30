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
    text(46,144,tag,24,acc)
    if heading:text(43,224,heading,53)
    if desc:note(46,288,desc,30,sub)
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
    rect(46,728,7,104,orange,3)
    text(72,767,a,33,fg,limit=595)
    note(72,823,b,30,sub)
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
    page(2,'01    /    先猜一次','你会接哪个字？','看到问号，试着在心里填个字。')
    rect(46,339,628,253,white,24)
    text(81,430,'我咬了一口苹果，',51)
    text(81,531,'味道很',51)
    rect(249,463,85,85,pale,13);mid(291,524,'？',53,blue)
    for i,t in enumerate(['甜','酸','怪']):
        x=46+i*217
        pill(x,624,194,79,t,[blue,pale,pale][i],white if not i else ink,42)
    end('你能想到好几个答案。','大模型也会给各种接法打分。它怎么读题？')
    save(2)
    page(3,'02    /    切分与编号    TOKEN','一句话先变成一串编号','分词器按自己的规则切开文字，再查词表。')
    rect(46,335,628,340,white,21)
    mid(360,413,'我咬了一口苹果，味道很',43)
    for i,(s,num,w) in enumerate(zip(['我','咬','了','一口','苹果','，','味道','很'],[12,58,19,72,36,8,47,25],[55,55,55,86,88,49,86,55])):
        if not i:x=62
        pill(x,463,w,63,s,blue if i==4 else pale,white if i==4 else ink,30)
        arrow(x+w/2,539,x+w/2,564,muted,2.5)
        mid(x+w/2,617,str(num),32,blue if i==4 else ink)
        x+=w+8
    mid(360,662,'教学示例  ·  不同模型的切法和编号可能不同',21,muted)
    end('每一小块叫一个 Token。','可以是一个字、几个字，甚至只是字的一部分。')
    save(3)
    page(4,'03    /    词嵌入    EMBEDDING','编号 36 有什么用？','模型用编号查表，取出「苹果」对应的一组数。')
    rect(46,334,628,355,white,22)
    for i,(s,v) in enumerate([('35',['0.1','0.7','−0.2']),('36',['0.8','−0.3','0.5']),('37',['−0.6','0.2','0.4'])]):
        y=391+77*i
        if i==1:rect(70,y-43,580,66,blue,12)
        for x,num in zip([123,269,421,566],[s]+v):mid(x,y,num,32,white if i==1 else muted)
    path('M70 457 H57 V617 H68',orange,3);arrow(62,617,72,617,orange,3)
    text(81,632,'苹果',37,blue)
    path('M188 618 H225',orange,4)
    text(253,632,'[ 0.8,  −0.3,  0.5 ]',35)
    mid(360,673,'简化为 3 个数，数值仅作示意',21,muted)
    end('这组数叫向量，训练会调整它。','同一个编号，每次都能查到同一组初始数值。')
    save(4)
    page(5,'04    /    自注意力    SELF-ATTENTION','同一个苹果，两种意思','两句里的「苹果」起初查到同一行向量。')
    for i,(a,b,c) in enumerate([('我','咬了一口','水果'),('我','投资了','公司')]):
        y=330+162*i
        rect(46,y,628,146,white,18)
        text(70,y+106,a,33)
        pill(117,y+58,159,67,b,pale,blue,34)
        pill(317,y+58,99,67,'苹果',ink,white,37)
        path(f'M194 {y+49} Q278 {y-14} 366 {y+49}',orange,5)
        arrow(439,y+92,508,y+92)
        text(539,y+105,c,38,blue)
    mid(360,679,'连线标出语境线索，并非实测的注意力权重',21,muted)
    text(46,750,'Transformer 靠自注意力读前文。',35)
    note(46,802,'「咬」和「投资」等线索会按不同权重汇入向量。')
    note(46,846,'经过多层计算，两处「苹果」的表示就有了区别。')
    save(5)
    page(6,'05    /    生成下一块    DECODING','为什么这次接了「甜」？','读到「很」时，模型已结合前文，给每种接法打分。',True)
    rect(46,334,628,338,'#1c355f',22)
    text(77,393,'我咬了一口苹果，味道很',33)
    for i,(label,val) in enumerate([('甜',60),('酸',25),('怪',5),('其他',10)]):
        y=445+54*i
        text(77,y+11,label,28)
        rect(164,y-13,378,24,'#38527e',6)
        rect(164,y-13,378*val/100,24,sun if not i else '#7aacff',6)
        text(640,y+10,str(val)+'%',28,white,'end')
    mid(360,651,'示意分布  ·  「其他」合并了词表中剩余的候选项',20,sub)
    text(46,737,'分数转成概率后，怎么选？',35,sun)
    note(46,791,'每次取最高的，就选「甜」。按概率抽取，')
    note(46,836,'也可能抽到「酸」。60% 说的是接法，不能证明苹果甜。')
    save(6)
    page(7,'06    /    训练与生成    TRAINING','模型怎么学会接话？','训练时，原文就能提供练习题和参考答案。')
    rect(46,332,628,181,white,18)
    text(73,382,'原文',25,muted)
    text(71,462,'我咬了一口苹果，味道很',37)
    pill(529,405,83,76,'甜',blue,white,44)
    path('M72 487 H511',orange,5)
    for i,t in enumerate(['看前文预测','对照原文','调整参数']):
        x=46+i*220
        pill(x,559,187,73,t,pale,blue,27)
        if i<2:arrow(x+191,596,x+213,596,blue,3)
    mid(360,683,'给「甜」的概率越低，这道题就扣分越多。',25,muted)
    text(46,753,'训练时调参数，平时回答用学到的参数。',33)
    note(46,806,'从大量例子里，模型还能学到解题步骤，有时')
    note(46,849,'能把它们用在新题上。答对与否仍需检验。')
    save(7)
    page(8,'07    /    自回归生成    GENERATION','接完一个，再接一个','每次选出的片段，都会变成下一轮的前文。')
    rect(46,326,628,334,white,22)
    for i,(s,t) in enumerate([('…味道很','甜'),('…味道很甜','。'),('…味道很甜。','结束')]):
        y=387+i*89
        mid(95,y,f'0{i+1}',24,muted)
        text(149,y,s,36)
        arrow(407,y-11,474,y-11,blue,3)
        pill(498,y-45,140,64,t,blue if i==0 else pale,white if i==0 else ink,33)
    mid(360,637,'句号也能是一个片段。这里用「结束」表示停止信号。',21,muted)
    text(46,731,'切分编号 → 查向量 → 结合前文 → 选下一块',30,blue)
    note(46,790,'你只说咬了一口。它能接出「甜」，却没尝过。')
    text(46,843,'下一集    /    为什么 AI 会编出细节？',32)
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
