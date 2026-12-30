# 第一季 ｜ 从大模型到 AI 员工

[A 版封面](covers.jpg) · [B 版封面](covers-b.jpg) · [同页对比](compare.jpg) · [项目主页](https://github.com/GroundedCoreAI/nexusdesk)

20 期，每期两套 8 张，均为 1440 × 1920（3:4）。A 版用图表和案例解释原理，B 版用物件和短句示意。下载解压后打开 index.html，按左右键换期，点击 A 或 B 切换版本并复制相应发布稿。选用同一版本的 01.jpg 到 08.jpg 发布。第一期的实验在 A 版文末，其余各期可看第 7 张。

本季采用虚构的发布会故事。台灯参数、退票时间、名单与评测数字均为教学示例。没有连接生产系统或实测 NexusDesk。连接器、沙箱、后台核验、审批与回执等实验依赖具体部署和外部工具。演练时使用虚构资料、测试身份和模拟发送端。插画由 AI 生成，发布时请按所用平台的提示标识。


## 认识模型

- EP01 ｜ 大模型到底怎么写出一句话？　[A 原理图解](EP01/) · [B 少字插图](EP01/visual/)
- EP02 ｜ AI 编的数字怎么这么真？　[A 原理图解](EP02/) · [B 少字插图](EP02/visual/)
- EP03 ｜ 同一个 AI 怎么差这么多？　[A 原理图解](EP03/) · [B 少字插图](EP03/visual/)
- EP04 ｜ 聊得越久 AI 越糊涂？　[A 原理图解](EP04/) · [B 少字插图](EP04/visual/)
- EP05 ｜ 关掉聊天框 AI 还记得我吗？　[A 原理图解](EP05/) · [B 少字插图](EP05/visual/)

## 给 AI 工作工具

- EP06 ｜ AI 怎么查到最新报名数？　[A 原理图解](EP06/) · [B 少字插图](EP06/visual/)
- EP07 ｜ 给 AI 一百页它怎么找答案？　[A 原理图解](EP07/) · [B 少字插图](EP07/visual/)
- EP08 ｜ 教 AI 一次下次还会做吗？　[A 原理图解](EP08/) · [B 少字插图](EP08/visual/)
- EP09 ｜ AI 和业务系统怎么接上线？　[A 原理图解](EP09/) · [B 少字插图](EP09/visual/)
- EP10 ｜ 为什么给 AI 单独一台电脑？　[A 原理图解](EP10/) · [B 少字插图](EP10/visual/)

## 让任务有始有终

- EP11 ｜ 会聊天的 AI 怎么变成员工？　[A 原理图解](EP11/) · [B 少字插图](EP11/visual/)
- EP12 ｜ 事情一多 AI 先做哪件？　[A 原理图解](EP12/) · [B 少字插图](EP12/visual/)
- EP13 ｜ AI 卡住后怎么换条路？　[A 原理图解](EP13/) · [B 少字插图](EP13/visual/)
- EP14 ｜ 干到一半断了 AI 怎么接着干？　[A 原理图解](EP14/) · [B 少字插图](EP14/visual/)
- EP15 ｜ AI 能自己查出错误吗？　[A 原理图解](EP15/) · [B 少字插图](EP15/visual/)

## 组织和验收团队

- EP16 ｜ 一个 AI 能赢十个 AI 吗？　[A 原理图解](EP16/) · [B 少字插图](EP16/visual/)
- EP17 ｜ 三个 AI 交接怎么漏了一句？　[A 原理图解](EP17/) · [B 少字插图](EP17/visual/)
- EP18 ｜ AI 要通讯录你会给吗？　[A 原理图解](EP18/) · [B 少字插图](EP18/visual/)
- EP19 ｜ AI 忙了一天到底做对几件？　[A 原理图解](EP19/) · [B 少字插图](EP19/visual/)
- EP20 ｜ 一个真人能开家公司吗？　[A 原理图解](EP20/) · [B 少字插图](EP20/visual/)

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
