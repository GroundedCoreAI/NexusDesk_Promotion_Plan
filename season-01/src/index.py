from pathlib import Path
import json
root=Path(__file__).resolve().parent.parent
intro='''# 第一季 ｜ 从大模型到 AI 员工

[A 版封面](covers.jpg) · [B 版封面](covers-b.jpg) · [同页对比](compare.jpg) · [项目主页](https://github.com/GroundedCoreAI/nexusdesk)

20 期，每期两套 8 张，均为 1440 × 1920（3:4）。A 版用图表和案例解释原理，B 版用物件和短句示意。下载解压后打开 index.html，按左右键换期，点击 A 或 B 切换版本并复制相应发布稿。选用同一版本的 01.jpg 到 08.jpg 发布。第一期的实验在 A 版文末，其余各期可看第 7 张。

本季采用虚构的发布会故事。台灯参数、退票时间、名单与评测数字均为教学示例。没有连接生产系统或实测 NexusDesk。连接器、沙箱、后台核验、审批与回执等实验依赖具体部署和外部工具。演练时使用虚构资料、测试身份和模拟发送端。插画由 AI 生成，发布时请按所用平台的提示标识。

'''
posts=[]
for i in range(1,21):
    if i%5==1:intro+='\n## '+['认识模型','给 AI 工作工具','让任务有始有终','组织和验收团队'][i//5]+'\n\n'
    ep=f'EP{i:02}'
    pair=[(root/ep/d/'README.md').read_text().split('---')[0].split('![')[0].strip()[2:] for d in ('','visual')]
    posts.append(pair)
    intro+=f'- {pair[0].splitlines()[0]}　[A 原理图解]({ep}/) · [B 少字插图]({ep}/visual/)\n'
intro+='''
## 编辑与重新导出

安装 Python 3、fontTools、Noto Sans CJK SC 常规与粗体、fontconfig、Inkscape 1.4 及 ImageMagick 6。在本季目录执行以下命令。

```sh
python3 src/build.py
python3 src/check.py
python3 src/index.py
montage -define jpeg:size=600x800 EP*/01.jpg -tile 5x4 -geometry 324x432+6+6 -background '#e6edf7' -quality 90 covers.jpg
montage -define jpeg:size=600x800 EP*/visual/01.jpg -tile 5x4 -geometry 324x432+6+6 -background '#e6edf7' -quality 90 covers-b.jpg
montage -define jpeg:size=800x1066 EP02/04.jpg EP07/03.jpg EP16/05.jpg EP20/06.jpg EP02/visual/04.jpg EP07/visual/03.jpg EP16/visual/05.jpg EP20/visual/06.jpg -tile 4x2 -geometry 432x576+6+6 -background '#dae5f5' -quality 92 compare.jpg
```

build.py 默认导出 EP02 至 EP20 的两个版本。可指定期数，如 `python3 src/build.py 2 7`。EP01 独立保留，见 src/ep01.py 与 src/ep01-notes.md。src/cards.txt 保存详细版原稿，examples.txt 补充示例，visual.txt 保存插图、标签与结论，posts.txt 保存发布稿素材。references.txt 和 build.py 中的 refids 对应技术阅读材料。重新生成前请保存直接修改的 SVG。SVG 依赖 src 下的图片，移动时保留目录结构。
'''
(root/'README.md').write_text(intro)
(root/'index.html').write_text('''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>从大模型到 AI 员工 · NexusDesk</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#eff3fb;font:16px/1.7 system-ui;color:#12213b}main{max-width:1360px;margin:auto;padding:18px}header,nav{display:flex;gap:10px;align-items:center;flex-wrap:wrap}header{justify-content:space-between;padding:16px 0}b,a{color:#154edb}h1{font-size:clamp(23px,4vw,43px);line-height:1.25}button,select{color:#11244d;font:inherit;padding:9px;border-radius:10px;border:1px solid #c1d2ed;background:white;max-width:100%;cursor:pointer}button:disabled{opacity:.4}#cards{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;margin-bottom:20px}img{display:block;width:100%;border-radius:10px;box-shadow:0 4px 14px #17377a12}article{background:white;border-radius:16px;padding:24px;max-width:800px}textarea{width:100%;height:300px;font:inherit;border:0;margin:12px 0;resize:vertical}#copy,button[aria-pressed=true]{background:#164ede;color:white} @media(max-width:970px){#cards{grid-template-columns:repeat(2,1fr)}}@media(max-width:550px){#cards{display:block}img{margin-bottom:14px}main{padding:10px}}</style>
<main><header><b>AI 创业实验室　 /　NexusDesk</b><a href="https://github.com/GroundedCoreAI/nexusdesk">探索开源项目 ↗</a></header><nav><select aria-label="选期" id="pick"></select><button id="a">A 原理图解</button><button id="b">B 少字插图</button><button id="prev">← 上期</button><button id="next">下期 →</button></nav>
<h1 id="title"></h1><div id="cards"></div><article><b>微信发布稿</b><textarea id="post" readonly aria-label="发布文案"></textarea><button id="copy">复制文案</button>　<a id="link">图文稿和延伸阅读</a></article><p>第一季 · 从大模型到 AI 员工　/　模拟案例 · AI 生成插画</p></main>
<script>
const list='''+json.dumps(posts,ensure_ascii=False)+''';
const el=id=>document.getElementById(id);
list.forEach((s,i)=>el('pick').add(new Option(s[0].split('\\n')[0],i)));
let current=0,b=0;
el('a').onclick=()=>{b=0;show(current)};
el('b').onclick=()=>{b=1;show(current)};
function show(i){
current=Math.min(19,Math.max(0,i));const base='EP'+String(current+1).padStart(2,'0')+'/'+(b?'visual/':'');
el('a').setAttribute('aria-pressed',!b);el('b').setAttribute('aria-pressed',!!b);
el('pick').selectedIndex=current;el('prev').disabled=current===0;el('next').disabled=current===19;
el('title').textContent=list[current][b].split('\\n')[0];el('post').value=list[current][b];el('link').href=base+'README.md';
el('cards').replaceChildren();el('copy').textContent='复制文案';
for(let j=1;j<=8;j++){const a=document.createElement('a'),img=new Image();img.src=base+'0'+j+'.jpg';img.alt=base+'第'+j+'张';a.href=img.src;a.append(img);el('cards').append(a)}
location.hash=String(current+1)+(b?'B':'A');
}
el('pick').onchange=e=>show(+e.target.value);el('prev').onclick=()=>show(current-1);el('next').onclick=()=>show(current+1);
onkeydown=e=>{if(['SELECT','TEXTAREA'].includes(e.target.tagName))return;if(e.key==='ArrowLeft')show(current-1);if(e.key==='ArrowRight')show(current+1)};
el('copy').onclick=async()=>{try{await navigator.clipboard.writeText(el('post').value);el('copy').textContent='已复制'}catch(e){el('post').select();el('copy').textContent='已选中，请手动复制'}};
onhashchange=()=>{b=Number(/b$/i.test(location.hash));show((parseInt(location.hash.slice(1))||1)-1)};onhashchange();
</script></html>''')
