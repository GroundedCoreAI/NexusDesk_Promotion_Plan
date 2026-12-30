# 第一季 ｜ 从大模型到 AI 员工

[第一期试读](EP01/) · [全季封面](covers.jpg) · [项目主页](https://github.com/GroundedCoreAI/nexusdesk)

下载到本地后用浏览器打开 index.html，按左右键切换每期。每期 README 顶部至分隔线之间为发布稿，后面是逐页文字和延伸阅读。01.jpg 到 08.jpg 为发布成品。第一期为 1440 × 2560（9:16），其余各期为 1440 × 1920。第一期的无字底图在 EP01/stills，编辑 SVG 时请保留该目录。第一期使用独立图解，实验在该期文末。其余各期第 7 张为实验建议。

本季采用虚构的发布会故事。台灯参数、退票时间、名单与评测数字均为教学示例。没有连接生产系统或实测 NexusDesk。连接器、沙箱、后台核验、审批与回执等实验依赖具体部署和外部工具。演练时使用虚构资料、测试身份和模拟发送端。插画由 AI 生成，发布时请按所用平台的提示标识。


## 认识模型

- [EP01 ｜ 大模型到底怎么写出一句话？](EP01/)
- [EP02 ｜ AI 编的数字怎么这么真？](EP02/)
- [EP03 ｜ 同一个 AI 怎么差这么多？](EP03/)
- [EP04 ｜ 聊得越久 AI 越糊涂？](EP04/)
- [EP05 ｜ 关掉聊天框 AI 还记得我吗？](EP05/)

## 给 AI 工作工具

- [EP06 ｜ AI 怎么查到最新报名数？](EP06/)
- [EP07 ｜ 给 AI 一百页它怎么找答案？](EP07/)
- [EP08 ｜ 教 AI 一次下次还会做吗？](EP08/)
- [EP09 ｜ AI 和业务系统怎么接上线？](EP09/)
- [EP10 ｜ 为什么给 AI 单独一台电脑？](EP10/)

## 让任务有始有终

- [EP11 ｜ 会聊天的 AI 怎么变成员工？](EP11/)
- [EP12 ｜ 事情一多 AI 先做哪件？](EP12/)
- [EP13 ｜ AI 卡住后怎么换条路？](EP13/)
- [EP14 ｜ 干到一半断了 AI 怎么接着干？](EP14/)
- [EP15 ｜ AI 能自己查出错误吗？](EP15/)

## 组织和验收团队

- [EP16 ｜ 一个 AI 能赢十个 AI 吗？](EP16/)
- [EP17 ｜ 三个 AI 交接怎么漏了一句？](EP17/)
- [EP18 ｜ AI 要通讯录你会给吗？](EP18/)
- [EP19 ｜ AI 忙了一天到底做对几件？](EP19/)
- [EP20 ｜ 一个真人能开家公司吗？](EP20/)

## 编辑与重新导出

安装 Python 3、fontTools、Noto Sans CJK SC 常规与粗体、fontconfig、Inkscape 1.4 及 ImageMagick 6。在本季目录执行以下命令。

```sh
python3 src/build.py
python3 src/index.py
montage -define jpeg:size=600x800 EP*/01.jpg -tile 5x4 -geometry 420x560+5+5 covers.jpg
```

第一期的图中文字与布局在 src/ep01.py，技术说明在 src/ep01-notes.md。只更新第一期可将第一条命令改为 `python3 src/build.py 1`。原始数据在 src/cards.txt，每期 8 行、各期之间空 1 行，竖线分栏。src/posts.txt 每行是一篇发布稿的两段正文。src/references.txt 和 build.py 中的 refids 对应技术阅读材料。重新生成会覆盖各期同名文件，先保存直接修改过的 SVG。SVG 使用相对路径引用 src 的两张插画，移动时保留目录结构。微信发布请选择 JPG。
