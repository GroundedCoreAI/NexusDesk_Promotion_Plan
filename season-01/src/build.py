"""Generate editable SVGs and 1440x1920 publishing images. Run from any folder."""
from pathlib import Path
from html import escape
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp,sys,os,re
from fontTools.ttLib import TTFont
src=Path(__file__).resolve().parent
root=src.parent
episodes=[[line.split('|') for line in block.splitlines()] for block in (src/'cards.txt').read_text().strip().split('\n\n')]
assert len(episodes)==20 and all([len(r) for r in ep]==[4,4,5,4,4,5,4,4] for ep in episodes[1:])
poses=[-1,-2,0,1,2,3,4,5,6,7,-3,9,10,11,12,-4,13,14,15,-4]
labels=['','现场故事','图解原理','对照看','关键细节','进一步想想','NexusDesk 实验','本期结论']
refs=(src/'references.txt').read_text().splitlines()
refids=[3,9,1,1,10,13,8,5,4,12,0,0,11,7,6,2,2,0,6,0]
fonts=[]
for weight in ['Regular','Bold']:
    path,index=sp.check_output(['fc-match','-f','%{file}|%{index}','Noto Sans CJK SC:style='+weight],text=True).split('|')
    f=TTFont(path,fontNumber=int(index))
    fonts.append((f.getBestCmap(),f['hmtx'],f['head'].unitsPerEm))
def width(s,b=True):
    cmap,hmtx,unit=fonts[int(b)]
    return sum(hmtx[cmap[ord(c)]][0] for c in s)/unit
def wrap(s,size,limit,b=False):
    lines=[]
    while s:
        t=1
        while t<len(s) and width(s[:t+1],b)*size<limit:t+=1
        if t<len(s):
            while t>1 and (s[t] in '，、。？！：；」）》％”' or s[t-1] in '「（《“' or re.match('[a-zA-Z0-9]',s[t-1]) and re.match('[a-zA-Z0-9]',s[t])):t-=1
        lines.append(s[:t].strip())
        s=s[t:].strip()
    if len(lines)>1 and len(lines[-1])<5:
        prefix,tail=lines[-2:]
        while len(tail)<5 and len(prefix)>5:
            prefix,tail=prefix[:-1],prefix[-1]+tail
        if tail[0] not in '，。？！、」 ' and prefix[-1] not in '「（' and not re.match('[a-zA-Z0-9]',prefix[-1]+tail[0]):
            lines[-2:]=[prefix,tail]
    return lines
blue='#124cdb'
ink='#0e1e39'
orange='#ff7724'
white='#ffffff'
from concurrent.futures import ProcessPoolExecutor
visual=[[s.split('|') for s in p.splitlines()] for p in (src/'visual.txt').read_text().strip().split('\n\n')]
assert len(visual)==19 and all([len(row) for row in ep]==[7,6,7,5,6,5,7] for ep in visual)
pale='#e1ebff'; muted='#465977';sun='#ffba56'
examples=[[v.split('/') for v in t.split('|')] for t in (src/'examples.txt').read_text().splitlines()]
def render(pair):
    k,B=pair
    ep=episodes[k-1]
    a,b,topic,deck=ep[0]
    slides=visual[k-2]
    folder=root/f'EP{k:02}'
    if B:folder=folder/'visual'
    folder.mkdir(exist_ok=True)
    def rect(x,y,w,h,c,r=0):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
    def dot(x,y,r,c):
        add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
    def line(x,y,X,Y,c=blue,w=3):
        add(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
    def arrow(x,y,X,Y,c=orange):
        line(x,y,X,Y,c,4)
        for d in (-10,10):
            if x==X:line(X,Y,X+d,Y-13,c,4)
            else:line(X,Y,X-12,Y+d,c,4)
    def txt(x,y,s,z=32,c=None,l=626,bold=True,align='start'):
        z=min(z,int(l/width(s,bold)))
        left=x-width(s,bold)*z*{'start':0,'middle':.5,'end':1}[align]
        assert z>=20 and left>=28 and left+width(s,bold)*z<=692,(k,B,j,s,z,left)
        add(f'<text x="{x}" y="{y}" font-family="Noto Sans CJK SC" font-size="{z}" font-weight="{700 if bold else 400}" text-anchor="{align}" fill="{c or fg}">{escape(s)}</text>')
    def mid(x,y,s,z=32,c=None,l=626):
        txt(x,y,s,z,c,l,True,'middle')
    def pill(x,y,w,h,s,bg=pale,c=blue,z=33):
        rect(x,y,w,h,bg,15)
        size=min(z,int((w-18)/width(s)))
        mid(x+w/2,y+h/2+size*.35,s,size,c,w-18)
    def art(n,x,y,w,robot=False):
        m=2 if n<0 else 4
        if robot:
            file='N.png' if n<0 else 'poses.png'
            key=-n-1 if n<0 else n
        else:
            file='items.jpg' if n<16 else 'tools.jpg'
            key=n%16
        col,row=key%m,key//m
        id='c'+str(len(parts))
        dx=.04 if robot and n in [5,9] else 0
        link=('../' if B else '')+'../src/'+file
        add(f'<clipPath id="{id}"><rect x="{x}" y="{y}" width="{w*(1-dx)}" height="{w}"/></clipPath><image xlink:href="{link}" x="{x-w*col}" y="{y-w*row}" width="{m*w}" height="{m*w}" clip-path="url(#{id})"/>')
    def block(x,y,s,z,l,c=ink):
        lines=wrap(s,z,l,True)
        if len(lines)>2:z-=4;lines=wrap(s,z,l,True)
        assert len(lines)<=2,(k,j,s)
        for i,t in enumerate(lines):mid(x,y+(i-(len(lines)-1)/2)*z*1.4,t,z,c,l)
    for j,row in enumerate(ep):
        parts=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1440" height="1920" viewBox="0 0 720 960">']
        add=parts.append
        dark=not B and not j
        fg=white if dark else ink
        accent=sun if dark else blue
        rule='#43597b' if dark else '#ccd7eb'
        rect(0,0,720,960,ink if dark else white if B else '#f5f7fc')
        rect(46,39,28,28,accent,7);dot(68,44,5,orange)
        txt(88,62,'AI 创业实验室',23)
        txt(674,61,f'图解 AI    /    EP {k:02}',22,fg,300,True,'end')
        rect(46,88,628,2,rule)
        rect(46,874,628,2,rule)
        txt(46,924,'NexusDesk',23)
        for i in range(8):rect(254+27*i,912,21,6,orange if i==j else rule,3)
        txt(674,924,f'0{j+1}  /  08',22,fg,95,True,'end')
        txt(46,146,topic if not j else topic.split(' · ')[-1]+'    /    '+topic.split(' · ')[0],25,accent)
        if not j:
            size=min(88,int(620/max(width(a),width(b))))
            txt(41,257,a,size)
            txt(41,365,b,size,accent)
            if B:
                art(poses[k-1],40,415,408,True)
                art(int(slides[0][0].split()[0]),458,468,191)
                pill(432,691,238,75,topic.split(' · ')[-1],blue,white,31)
            else:
                txt(47,442,deck,33,white,624,False)
                steps=slides[1][2:-1]
                for x in range(57,675,24):
                    for y in range(505,810,24):dot(x,y,1.4,'#294366')
                for i in range(13):
                    dy=(i-6)*19
                    add(f'<path d="M65 665 C 208 {665+dy*2} 248 {665-dy*1.4} 360 665 S 558 {665+dy*2} 655 665" fill="none" stroke="{"#84b9ff" if i%3 else sun}" stroke-width="2" opacity=".75"/>')
                for i,s in enumerate(steps):
                    x=137+i*222
                    dot(x,665,87,white if i<2 else sun)
                    mid(x,642,'0'+str(i+1),23,blue)
                    block(x,690,s,27,150,ink)
        else:
            ids,t,*data,summary=slides[j-1]
            pics=[int(v) for v in ids.split()]
            title,*items,body=row
            txt(42,229,t if B else title,55)
            if B:
                rect(42,765,636,96,'#edf3ff',20)
                rect(42,790,7,46,blue,3)
                mid(362,825,summary,35,ink,594)
                if j in [1,3,7]:
                    for i in range(2):
                        x=191+338*i
                        mid(x,311,data[2*i],31,blue,296)
                        art(pics[i],x-120,347,240)
                        pill(x-145,616,290,86,data[2*i+1],pale if not i else blue,blue if not i else white,33)
                    rect(359,291,2,424,rule)
                elif j in [2,5]:
                    if j==2:
                        for i,s in enumerate(data):
                            x=141+i*219
                            mid(x,349,'0'+str(i+1),30,blue)
                            art(pics[i],x-91,378,182)
                            if i<2 and k not in (3,4,8,17,20):arrow(x+91,470,x+123,470)
                            block(x,637,s,35,193)
                    else:
                        for i,s in enumerate(data):
                            y=342+151*i
                            art(pics[i],81,y-67,132)
                            dot(274,y,27,blue)
                            mid(274,y+10,str(i+1),28,white)
                            txt(334,y+13,s,37,ink,324)
                            if i<2:rect(235,y+74,407,2,rule)
                elif j==4:
                    for i,s in enumerate(data):
                        x=205+i*309
                        art(pics[i],x-114,318,228)
                        block(x,627,s,33,268)
                    arrow(333,435,386,435) if k in (2,12,13,14,15,18,19) else rect(359,324,2,292,rule)
                else:
                    art(poses[k-1],46,342,265,True)
                    for i,s in enumerate(data):
                        y=374+202*i
                        art(pics[i],339,y-81,123)
                        block(566,y-3,s,30,191)
                    rect(324,291,2,399,rule)
                    mid(360,721,'NexusDesk  ·  模拟实验',23,muted)
            else:
                mid(360,295,summary,32,blue,620)
                rect(46,331,628,259,white,20)
                if j in [2,5]:
                    for i,s in enumerate(items):
                        x=153+207*i
                        dot(x,441,83,pale if i!=2 else '#ffebcf')
                        mid(x,411,'0'+str(i+1),22,blue)
                        block(x,467,s,27,146)
                        if i<2 and j==2 and k not in (3,4,8,17,20):arrow(x+87,441,x+116,441)
                    for i,value in enumerate(examples[k-2][int(j==5)]):mid(153+207*i,565,value,25,muted,189)
                elif j in [1,3,7]:
                    for i,s in enumerate(items):
                        x=207+306*i
                        mid(x,403,data[2*i],28,blue,268)
                        block(x,487,data[2*i+1],35,264)
                    rect(359,371,2,182,rule)
                else:
                    for i,s in enumerate(items):
                        y=398+120*i
                        pill(72,y-34,68,68,'0'+str(i+1),pale if i==0 else '#ffebcf',blue if i==0 else '#ad4900',25)
                        block(399,y+10,s,32,460)
                    rect(160,456,475,2,rule)
                for size in range(34,27,-1):
                    lines=wrap(body,size,620)
                    if len(lines)*size*1.48<=249:break
                assert len(lines)*size*1.48<=250,(k,j,body)
                for i,s in enumerate(lines):txt(48,732+size*.35+(i-(len(lines)-1)/2)*size*1.48,s,size,ink,622,False)
        add('</svg>')
        svg=folder/f'{j+1:02}.svg'
        svg.write_text('\n'.join(parts))
        png=sp.check_output(['inkscape',str(svg),'--export-type=png','--export-filename=-'])
        sp.run(['convert','png:-','-sampling-factor','4:4:4','-quality','91',str(svg.with_suffix('.jpg'))],input=png,check=True)
    intro,tip=(src/'posts.txt').read_text().splitlines()[k-1].split('|')
    name=a+(' ' if a.endswith('AI') or b.startswith('AI') else '')+b
    if B:tip=slides[5][1]+('' if slides[5][1].endswith('？') else '。')+slides[5][-1]
    post=f'# EP{k:02} ｜ {name}\n\n{intro}\n\n{tip}\n\n《从大模型到 AI 员工》 · 第 {k} 期，和我一起在 NexusDesk 做实验。\n\n#AI创业实验室 #NexusDesk #AI员工 #{topic.split(" · ")[-1]}\n\n故事与数据为虚构演示，插画由 AI 生成。\n\n---\n\n'
    post+=('[查看 A 版原理图解](../)' if B else '[查看 B 版少字插图](visual/)')+f' · [延伸阅读]({refs[refids[k-1]]})\n\n'
    for n,row in enumerate(ep):
        heading=name if n==0 else slides[n-1][1] if B else row[0]
        desc=deck if n==0 else slides[n-1][-1] if B else row[-1]
        post+=f'## {n+1:02} ｜ {heading}\n\n{desc}\n\n![{heading}]({n+1:02}.jpg)\n\n'
    (folder/'README.md').write_text(post.rstrip()+'\n')
    print(k,B,flush=True)
if __name__=='__main__':
    numbers=list(dict.fromkeys(map(int,sys.argv[1:]))) or range(2,21)
    if any(i not in range(2,21) for i in numbers):
        sys.exit("请指定 2 至 20 之间的期数，第一期使用独立脚本。")
    with ProcessPoolExecutor(5) as pool:
        list(pool.map(render,[(i,b) for i in numbers for b in (False,True)]))
