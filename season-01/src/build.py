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
def render(pair):
    k,j=pair
    if k==1:
        if j==0:
            import ep01
            ep01.make()
        return
    ep=episodes[k-1]
    a,b,topic,deck=ep[0]
    title,*items,body=ep[j]
    fg=white if j in [2,6] else ink
    accent='#ffca82' if fg==white else blue
    rule='#748dc7' if fg==white else '#b7c7e0'
    bg=['url(#sky)','#f2f6ff',blue,'#f6f8fd','#fff2df','#edf3ff','#0c2146','url(#sky)'][j]
    parts=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1440" height="1920" viewBox="0 0 720 960"><defs><linearGradient id="sky" x2="0.8" y2="1"><stop stop-color="#deebff"/><stop offset=".68" stop-color="#fff"/></linearGradient></defs>']
    add=parts.append
    def rect(x,y,w,h,color,r=0):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')
    def circle(x,y,r,c):
        add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
    def txt(x,y,s,size,c=fg,limit=620,bold=True,anchor='start'):
        size=min(size,int(limit/width(s,bold)))
        assert size>=18,(k,j,s,size)
        add(f'<text x="{x}" y="{y}" font-family="Noto Sans CJK SC" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{c}">{escape(s)}</text>')
    def art(n,x,y,w):
        m=2 if n<0 else 4
        key=-n-1 if n<0 else n
        file='N.png' if m==2 else 'poses.png'
        dx,dy=key%m,key//m
        left,right={5:(0,.06),6:(-.09,.01),9:(-.04,.03),8:(0,.02),10:(-.015,.02),11:(-.025,0),13:(0,.025)}.get(n,(0,0))
        if n==6:left=-.02
        add(f'<clipPath id="frame"><rect x="{x+left*w}" y="{y}" width="{w*(1-left-right)}" height="{w}"/></clipPath><image x="{x-dx*w}" y="{y-dy*w}" width="{w*m}" height="{w*m}" xlink:href="../src/{file}" clip-path="url(#frame)"/>')
    rect(0,0,720,960,bg)
    rect(48,36,32,32,white if fg==white else blue,8)
    circle(71,44,5,orange)
    txt(92,62,'AI 创业实验室',23)
    txt(672,61,'第一季   /   8 张图看懂 AI' if not j else f'EP {k:02}   /   {topic.split(" · ")[-1]}',21,fg,355,True,'end')
    rect(48,91,624,2,rule)
    rect(48,874,624,2,rule)
    txt(48,922,'NexusDesk   /   从大模型到 AI 员工' if not j else 'NexusDesk',20,fg,356)
    for u in range(8):rect(420+u*20,909,16,6,orange if u==j else rule,3)
    txt(672,922,f'0{j+1} / 08',21,fg,90,True,'end')
    if j==0:
        txt(49,151,topic,25,blue)
        size=min(91,int(620/max(width(a),width(b))))
        txt(43,263,a,size)
        txt(43,369,b,size,blue)
        txt(49,436,deck,31,ink,620,False)
        if k==16:
            art(-4,271,467,380)
        else:
            art(poses[k-1],265,453,412)
        txt(51,621,'E P I S O D E',20)
        txt(43,746,f'{k:02}',138,blue)
        rect(52,782,62,10,orange)
    else:
        rect(50,138,8,24,orange)
        txt(72,159,labels[j],23,accent if j!=4 else '#9f4106')
        txt(671,158,'拾光灯发布会   /   模拟案例',19,fg,290,False,'end')
        txt(45,245,title,57)
        if j in [1,7]:
            rect(48,292,624,272,white,26)
            art(poses[k-1] if j==1 else poses[k%20],65 if j==1 else 440,322,211)
            x=292 if j==1 else 74
            for size in range(33,24,-1):
                groups=[wrap(s,size,350,True) for s in items]
                if sum(map(len,groups))<=5:break
            gap=size*1.36
            y=428-(sum(map(len,groups))-1)*gap/2+size*.36-9
            for i,lines in enumerate(groups):
                for line in lines:
                    txt(x,y,line,size,blue if i else ink,350)
                    y+=gap
                y+=18
        elif j==2:
            rect(70,426,580,4,'#a8cafa')
            for i,s in enumerate(items):
                x=143+217*i
                circle(x,428,94,white if i<2 else '#ffc57d')
                txt(x,405,f'0{i+1}',21,blue,75,True,'middle')
                txt(x,463,s,35,ink,171,True,'middle')
        else:
            if j in [4,6]:
                rect(48,288,624,282,white if j==4 else '#1852da',25)
                rect(75,428,570,2,'#ebcfad' if j==4 else '#8dbbff')
            for i,s in enumerate(items):
                y=331+97*i if j==5 else 357+143*i
                if j in [3,5]:
                    rect(48,y-(43 if j==5 else 63),624,86 if j==5 else 126,white if j==5 else ('#163461' if i else '#deebff'),18)
                c=white if j==6 or j==3 and i else '#ac420b' if j==4 and i else ink
                label={3:'AB',4:'?!',5:'123',6:'12'}[j][i]
                txt(93,y+11,label,32,'#ffcd81' if c==white else '#ac420b' if j==4 else blue,45,True,'middle')
                rect(133,y-21,2,45,rule)
                lines=wrap(s,32,482,True)
                assert len(lines)<=2
                for m,t in enumerate(lines):txt(158,y+11+(m-(len(lines)-1)/2)*43,t,32,c,482)
        for size in range(34,27,-1):
            lines=wrap(body,size,619)
            if len(lines)<=5 and len(lines)*size*1.5<=256 and len(lines[-1])>=3:break
        assert len(lines)*size*1.5<=260,(k,j,body)
        for i,line in enumerate(lines):txt(49,722+size*.36+(i-(len(lines)-1)/2)*size*1.5,line,size,fg,620,False)
    add('</svg>')
    folder=root/f'EP{k:02}'
    folder.mkdir(exist_ok=True)
    svg=folder/f'{j+1:02}.svg'
    svg.write_text(''.join(parts))
    if not j:
        intro,tip=(src/'posts.txt').read_text().splitlines()[k-1].split('|')
        name=a+(' ' if a.endswith('AI') or b.startswith('AI') else '')+b
        post=f'# EP{k:02} ｜ {name}\n\n{intro}\n\n{tip}\n\n《从大模型到 AI 员工》 · 第 {k} 期，和我一起在 NexusDesk 做实验。\n\n#AI创业实验室 #NexusDesk #AI员工 #{topic.split(" · ")[-1]}\n\n故事与数据为虚构演示，插画由 AI 生成。\n\n---\n\n'
        for n,row in enumerate(ep):
            post+=f'## {n+1:02} ｜ {row[0]+(row[1] if not n else "")}\n\n'+' · '.join(row[1 if n else 2:-1])+'\n\n'+row[-1]+'\n\n'
        (folder/'README.md').write_text(post+f'技术延伸阅读 <{refs[refids[k-1]]}>\n\n'+''.join(f'![第 {n} 张]({n:02}.jpg)\n\n' for n in range(1,9)))
    png=sp.check_output(['inkscape',str(svg),'--export-type=png','--export-filename=-'])
    sp.run(['convert','png:-','-sampling-factor','4:4:4','-quality','93',str(svg.with_suffix('.jpg'))],input=png,check=True)
    print(k,j+1,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(render,[(i,j) for i in list(map(int,sys.argv[1:])) or range(1,21) for j in range(8)]))
