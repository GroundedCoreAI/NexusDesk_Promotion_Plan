from pathlib import Path
import json
root=Path(__file__).resolve().parent.parent
intro='''# 第一季 ｜ 从大模型到 AI 员工

[第一期试读](EP01/) · [全季封面](covers.jpg) · [项目主页](https://github.com/GroundedCoreAI/nexusdesk)

下载到本地后用浏览器打开 index.html，按左右键切换每期。每期 README 顶部至分隔线之间为发布稿，后面是逐页文字和延伸阅读。01.jpg 到 08.jpg 为发布成品。第一期为 1440 × 2560（9:16），其余各期为 1440 × 1920。第一期的无字底图在 EP01/stills，编辑 SVG 时请保留该目录。第一期使用独立图解，实验在该期文末。其余各期第 7 张为实验建议。

本季采用虚构的发布会故事。台灯参数、退票时间、名单与评测数字均为教学示例。没有连接生产系统或实测 NexusDesk。连接器、沙箱、后台核验、审批与回执等实验依赖具体部署和外部工具。演练时使用虚构资料、测试身份和模拟发送端。插画由 AI 生成，发布时请按所用平台的提示标识。

'''
posts=[]
for i in range(1,21):
    if i%5==1:intro+='\n## '+['认识模型','给 AI 工作工具','让任务有始有终','组织和验收团队'][i//5]+'\n\n'
    ep=f'EP{i:02}'
    post=(root/ep/'README.md').read_text().split('---')[0].strip()[2:]
    posts.append(post)
    intro+=f'- [{post.splitlines()[0]}]({ep}/)\n'
intro+='''
## 编辑与重新导出

安装 Python 3、fontTools、Noto Sans CJK SC 常规与粗体、fontconfig、Inkscape 1.4 及 ImageMagick 6。在本季目录执行以下命令。

```sh
python3 src/build.py
python3 src/index.py
montage -define jpeg:size=600x800 EP*/01.jpg -tile 5x4 -geometry 420x560+5+5 covers.jpg
```

第一期的图中文字与布局在 src/ep01.py，技术说明在 src/ep01-notes.md。只更新第一期可将第一条命令改为 `python3 src/build.py 1`。原始数据在 src/cards.txt，每期 8 行、各期之间空 1 行，竖线分栏。src/posts.txt 每行是一篇发布稿的两段正文。src/references.txt 和 build.py 中的 refids 对应技术阅读材料。重新生成会覆盖各期同名文件，先保存直接修改过的 SVG。SVG 使用相对路径引用 src 的两张插画，移动时保留目录结构。微信发布请选择 JPG。
'''
(root/'README.md').write_text(intro)
(root/'index.html').write_text('''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>从大模型到 AI 员工 · NexusDesk</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#eff3fb;font:16px/1.7 system-ui;color:#12213b}main{max-width:1360px;margin:auto;padding:18px}header,nav{display:flex;gap:10px;align-items:center;flex-wrap:wrap}header{justify-content:space-between;padding:16px 0}b,a{color:#154edb}h1{font-size:clamp(23px,4vw,43px);line-height:1.25}button,select{color:#11244d;font:inherit;padding:9px;border-radius:10px;border:1px solid #c1d2ed;background:white;max-width:100%;cursor:pointer}button:disabled{opacity:.4}#cards{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;margin-bottom:20px}img{display:block;width:100%;border-radius:10px;box-shadow:0 4px 14px #17377a12}article{background:white;border-radius:16px;padding:24px;max-width:800px}textarea{width:100%;height:300px;font:inherit;border:0;margin:12px 0;resize:vertical}#copy{background:#164ede;color:white} @media(max-width:970px){#cards{grid-template-columns:repeat(2,1fr)}}@media(max-width:550px){#cards{display:block}img{margin-bottom:14px}main{padding:10px}}</style>
<main><header><b>AI 创业实验室　 /　NexusDesk</b><a href="https://github.com/GroundedCoreAI/nexusdesk">探索开源项目 ↗</a></header><nav><select aria-label="选期" id="pick"></select><button id="prev">← 上期</button><button id="next">下期 →</button></nav>
<h1 id="title"></h1><div id="cards"></div><article><b>微信发布稿</b><textarea id="post" readonly aria-label="发布文案"></textarea><button id="copy">复制文案</button>　<a id="link">图文稿和延伸阅读</a></article><p>第一季 · 从大模型到 AI 员工　/　模拟案例 · AI 生成插画</p></main>
<script>
const list='''+json.dumps(posts,ensure_ascii=False)+''';
const el=id=>document.getElementById(id);
list.forEach((s,i)=>el('pick').add(new Option(s.split('\\n')[0],i)));
let current=0;
function show(i){
current=Math.min(19,Math.max(0,i));const base='EP'+String(current+1).padStart(2,'0')+'/';
el('pick').selectedIndex=current;el('prev').disabled=current===0;el('next').disabled=current===19;
el('title').textContent=list[current].split('\\n')[0];el('post').value=list[current];el('link').href=base+'README.md';
el('cards').replaceChildren();el('copy').textContent='复制文案';
for(let j=1;j<=8;j++){const a=document.createElement('a'),img=new Image();img.src=base+'0'+j+'.jpg';img.alt=base+'第'+j+'张';a.href=img.src;a.append(img);el('cards').append(a)}
location.hash=String(current+1);
}
el('pick').onchange=e=>show(+e.target.value);el('prev').onclick=()=>show(current-1);el('next').onclick=()=>show(current+1);
onkeydown=e=>{if(['SELECT','TEXTAREA'].includes(e.target.tagName))return;if(e.key==='ArrowLeft')show(current-1);if(e.key==='ArrowRight')show(current+1)};
el('copy').onclick=async()=>{try{await navigator.clipboard.writeText(el('post').value);el('copy').textContent='已复制'}catch(e){el('post').select();el('copy').textContent='已选中，请手动复制'}};
onhashchange=()=>show((parseInt(location.hash.slice(1))||1)-1);onhashchange();
</script></html>''')
