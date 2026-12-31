# 如何贡献

## 提交写作样例

请写出使用场景、原句、建议改法，再用一句话说明改动帮读者解决了什么问题。请用自己编写或可以公开的材料，不要贴同事的聊天记录、公司内部文档或真实联系方式。

## 更新技能

修改 skills/natural-chinese/SKILL.md 或其 references/ 下的示例，然后执行：

```sh
python3 scripts/package.py
python3 -m zipfile -l dist/natural-chinese.zip
```

确认压缩包只有一个顶层目录 natural-chinese，解压后可直接找到 SKILL.md、references/ 和 LICENSE。将更新后的安装包与源文件一起提交。

## 发布版本（维护者）

先修改 package.json 的版本，重新构建并提交安装包。将对应的 v 版本标签推送到 GitHub 后，用 GitHub Releases 新建该版本，把 dist/natural-chinese.zip 添加为下载附件。也可使用已登录的 GitHub CLI，例如：

```sh
gh release create v2.0.0 dist/natural-chinese.zip --verify-tag --title '说人话 v2.0.0' --notes '独立 Skill 包；解压后即可安装。'
```

[返回项目首页](README.md)
