# Git 与 GitHub 第一次操作

## 先分清几个词

Git 在电脑上记录文件的版本；GitHub 保存在线的远程仓库，供你和教师交换更新。本地文件夹是你编辑和运行代码的地方，GitHub 网页不会自动看到本地修改。

| 动作 | 含义 |
| --- | --- |
| clone／克隆 | 把远程仓库复制到电脑，同时建立两者的连接 |
| commit／提交 | 在本地记下一次修改及说明 |
| push／推送 | 把本地提交传到远程仓库 |
| pull／拉取 | 把远程的新提交取回并合并到本地 |

保存文件只是把编辑写入磁盘；commit 把修改记进本地历史；push 后教师才在 GitHub 上看到。

## 1. 先拿到访问权限

教师需要提供 HTTPS 仓库地址，并提前邀请你的 GitHub 账号作为协作者。先在 GitHub 接受邀请，并确认网页里能看到仓库。能看不一定能写；如果 push 提示没有权限，先联系教师。

第一周用教师配置好的共享仓库，不需要 Fork（复制出另一个远程仓库）、分支、PR 或 SSH。教师应避免在你练习时同时改动同一个文件。

## 2. 克隆到本地

1. 打开 VS Code，按 `Ctrl+Shift+P`，macOS 用 `Cmd+Shift+P`，这是查找操作的命令面板。
2. 搜索并选择 `Git: Clone`，粘贴教师给的 HTTPS 仓库地址。地址形如 `https://github.com/OWNER/REPOSITORY.git`，示例不可直接使用。
3. 选择电脑上的父文件夹，例如 Documents；克隆完成后点击 Open（打开）。
4. 左侧看到 README、project、lessons 等目录就成功了。只对教师确认来源的仓库接受信任提示。若出现浏览器登录，核对是 GitHub 官方页面，用自己的账号完成，再返回 VS Code。

接着完成 [环境准备](setup.md#3-找到正确的终端目录)。

## 3. 修改专用练习文件

打开 [git-practice.md](../homework/git-practice.md)，将“本周状态：尚未开始”改成“本周状态：已在本地修改”。不填写真实学号、电话等信息。按 `Ctrl+S`，macOS 用 `Cmd+S` 保存。

## 4. 查看并提交

1. 点击 VS Code 左侧 Source Control（源代码管理，分叉线形图标）。
2. 在 Changes 中点击 `git-practice.md`，查看修改前后的差异。
3. 点击该文件旁的 `+`，把它加入 Staged Changes（暂存区，即本次准备提交的修改）。只暂存自己检查过的文件。
4. 在消息框填写 `Update week 1 Git practice`，点击 Commit。
5. Changes 列表中不再显示该文件，说明这次修改已记入本地提交。如果提示配置姓名和邮箱，按 [常见问题](troubleshooting.md#git-尚未设置姓名和邮箱) 完成一次设置。

## 5. 推送并在网页确认

Source Control 右上角 `…` → Push。若要求登录，按 GitHub 官方浏览器流程完成，不在终端粘贴密码或 token。

打开 GitHub 仓库网页，刷新并打开 `homework/git-practice.md`，确认出现新的文字及提交说明。网页中看到修改才表示推送完成。若教师发布时保留了外层目录，按教师给的实际路径查找。

## 6. 下次开始前先同步

先确认本地改动已保存、提交并推送，再在 Source Control 的 `…` → Pull 拉取教师更新。如果还有未提交修改或提示冲突，先停下来找教师。同步成功后看当周讲义。

推送被拒绝时，不要用 Force Push（强制覆盖远程）或 Reset（重置历史）。保留本地文件和报错，按 [常见问题](troubleshooting.md) 联系教师。
