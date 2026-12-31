# 安装与验证

## 用命令安装

### Codex、Claude Code、Cursor

在项目目录运行以下命令。工具会提示选择客户端；若要直接指定，可在末尾加 `-a codex`、`-a claude-code` 或 `-a cursor`。需要全局安装时再加 `-g`。

```sh
npx skills add zacktian89/natural-chinese --skill natural-chinese
```

### Pi

```sh
pi install git:github.com/zacktian89/natural-chinese
```

Pi 会从仓库根目录的 package.json 发现 skills/。不需要把这个项目发布到 npm。

## 手动安装 ZIP

1. [下载独立 Skill 包](https://raw.githubusercontent.com/zacktian89/natural-chinese/main/dist/natural-chinese.zip)，解压得到 natural-chinese 文件夹。
2. 将整个文件夹放到下表任意一个适用的位置。确认 SKILL.md 直接位于 natural-chinese 下，不要重复套一层目录。
3. 新开一个会话；在 Pi 里也可以运行 `/reload`。

| 客户端 | 放置后应能找到的文件 |
| --- | --- |
| Codex（当前项目） | `.agents/skills/natural-chinese/SKILL.md` |
| Claude Code（当前项目） | `.claude/skills/natural-chinese/SKILL.md` |
| Cursor（当前项目） | `.cursor/skills/natural-chinese/SKILL.md` |
| Pi（当前用户） | `~/.pi/agent/skills/natural-chinese/SKILL.md` |

GitHub 绿色 Code 菜单的 Download ZIP 下载整个开发仓库。若用了这个入口，只复制解压后 skills/ 里的 natural-chinese 文件夹。

## 检查是否生效

在支持列出技能的客户端确认出现 natural-chinese，再试：“使用 natural-chinese，把‘我已经完成了对清单的核对工作’改得自然一些。”理想答案类似“我已经核对了清单”。单凭一句改写不能证明加载成功；还要检查技能列表里是否识别到了这个名称。

[返回项目首页](../README.md)
