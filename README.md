# 说人话 · Natural Chinese

让 AI 把中文写顺，同时守住原文的事实、数字和语气。适合工作通知、技术解释、数据周报和文章润色。无需 API Key 或额外服务。

**[下载 Skill 安装包（ZIP）](https://raw.githubusercontent.com/zacktian89/natural-chinese/main/dist/natural-chinese.zip)** · [安装指南](docs/install.md) · [使用示例](#使用示例) · [完整规则](skills/natural-chinese/SKILL.md) · [贡献指南](CONTRIBUTING.md)

## 快速开始

### 一条命令安装

```sh
npx skills add zacktian89/natural-chinese --skill natural-chinese
```

按提示选择客户端；Pi 用户也可以运行 `pi install git:github.com/zacktian89/natural-chinese`。不想用命令行？下载上面的 ZIP 后解压，按[客户端目录表](docs/install.md)放好即可。

### 第一次用

> 用「说人话」（natural-chinese）改下面这段工作通知。让读者一眼看到要做什么，保留截止时间；只给改后的正文。

在这句话后面贴原文。若只想调整语气，可以明确说“保留结构和术语，只改语气”。

## 使用示例

### 通知：把行动放前面

**改前：** 为保障周一的演示顺利开展，需要大家最晚于周五下班前完成测试机领取工作。

**改后：** 请最晚在周五下班前领走测试机，周一演示要用。

### 技术说明：区分已知和推测

**改前：** 从现有日志来看，在连接中断前出现了超时的情况，但暂时无法确认二者之间是否存在因果关系。

**改后：** 日志显示，连接中断前出现过超时。现在还不能确定断线是不是超时导致的。

[更多改写和自测题](skills/natural-chinese/references/examples.md) · [按读者需求组织信息：十组对照](skills/natural-chinese/references/reader-first-examples.md)

## 项目结构

```text
skills/natural-chinese/
├── SKILL.md                     客户端读取的入口与写作规则
└── references/                  改写对照、自测题、信息排序示例
docs/                            安装说明
scripts/                         构建安装包
dist/natural-chinese.zip          可直接解压使用的独立 Skill 包
```

## 贡献与许可

欢迎带着一句读起来不对劲的中文来提 [Issue](https://github.com/zacktian89/natural-chinese/issues)。[贡献指南](CONTRIBUTING.md)说明了怎么写对照样例、检查和打包。项目采用 [MIT 许可证](LICENSE)。
