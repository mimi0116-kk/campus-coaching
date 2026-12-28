# 常见问题

## 找不到终端或目录不对

VS Code 顶部“终端 → 新建终端”。Windows 输入 `Get-Location` 和 `Get-ChildItem`；macOS 输入 `pwd` 和 `ls`。应看到 project 和 lessons。没看到时，用“文件 → 打开文件夹”选择教学项目，再新建终端，不要在另一个项目中安装依赖。

## Python 命令不可用

Windows 先在新终端运行 `py --version`；macOS 用 `python3 --version`。安装后可能需要重开 VS Code。虚拟环境已经创建时，使用讲义中的 `.venv` 完整相对路径。仍失败，记录命令和报错发给教师，不随意更改系统 PATH 或删除其他 Python。

## Git 尚未设置姓名和邮箱

这两项会写入提交历史。先与教师确认使用的署名，邮箱建议用 GitHub Settings → Emails 显示的 noreply 地址，避免把私人邮箱写入公开历史。下面是本仓库的一次性设置，因此不改其他仓库。

在教学项目的 VS Code 终端运行，两行里的值都先替换成自己的：
```bash
git config user.name "YOUR_DISPLAY_NAME"
git config user.email "YOUR_GITHUB_NOREPLY_EMAIL"
```

这里是第一次提交前的身份设置；日常提交继续用图形界面。成功时通常没有输出，可运行 `git config user.name` 和 `git config user.email` 查看，然后回 Source Control 重试 Commit。若提示 not in a git directory，先确认打开的是克隆得到的文件夹。

## 保存了，教师还是看不到

文件名上的未保存标记消失，只说明保存完成。Source Control 仍有 Changes，说明还没 commit；已 commit 但网页没变化，检查是否已 Push，以及网页是不是同一个仓库。不要把“本地列表为空”当作已推送证明。

## 登录或权限失败

确认浏览器登录了教师邀请的 GitHub 账号，并接受协作者邀请。能看仓库不代表有写权限。不要发送密码、token 或验证码，也不要自己尝试绕过权限；把不含凭据的报错交给教师。

## 推送被拒绝或出现冲突

先保留当前文件和报错，不再重复同步。可把自己修改的文件复制到项目外临时文件夹作为备份，再联系教师。不要强制推送、删除仓库、丢弃修改或执行破坏性重置。教师确认差异后再一起处理。

## pip 或服务启动失败

`No module named uvicorn`：确认依赖是用本项目 `.venv` 的 Python 安装，再按原安装命令执行。

找不到 requirements.txt 或 main：通常是目录不对，回到第一项检查。

端口 8000 被占用：先找找自己是否已经开了一个服务器终端，按 Ctrl+C 停止旧服务。若不知道是哪个程序，保留报错联系教师，不随意结束其他进程。
