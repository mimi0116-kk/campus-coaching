# 工具准备

终端是输入项目命令的窗口；VS Code 是编辑代码的软件。Git 用来记录文件版本，GitHub 用来存放远程仓库。Python 用来运行代码。先安装工具，再按下一份指南克隆仓库，最后回到本页创建环境。

## 1. 安装与账号

- Git：从 <https://git-scm.com/downloads> 进入对应系统下载页。Windows 使用官方安装程序，默认选项即可；macOS 按该页指引安装 Git，可能需要 Apple Command Line Tools。安装后重新打开 VS Code。
- VS Code：从 <https://code.visualstudio.com/download> 下载。Windows 运行安装程序；macOS 把应用拖入 Applications。打开后在左侧 Extensions（扩展）里安装 Microsoft 发布的 Python 扩展。
- Python：建议使用 Python 3.11 或 3.12，便于和课堂环境一致。已有其他版本先告诉教师，不必自行卸载。从 <https://www.python.org/downloads/> 找对应版本和操作系统。Windows 使用安装向导，若提供“Add Python to PATH”则勾选；macOS 使用对应的 `.pkg` 安装程序，不修改系统自带 Python。
- 在浏览器登录 <https://github.com/>。账号注册和验证由自己完成，不向任何人发送密码、验证码或 token（可用于访问账号的凭据）。

## 2. 克隆并打开项目

按 [Git 与 GitHub 入门](git-github.md) 完成克隆并打开教学项目。教师提供的远程仓库应只包含这套教学材料。

## 3. 找到正确的终端目录

在 VS Code 顶部菜单选择“终端 → 新建终端”。左侧应看见 `project`、`lessons` 和 `README.md`。

Windows 终端输入：
```powershell
Get-Location
Get-ChildItem
py --version
```

macOS 终端输入：
```bash
pwd
ls
python3 --version
```

前两项显示文件夹位置与文件列表；最后一项应显示 Python 3.11.x 或 3.12.x。不要输入显示的输出。如果 Windows 打开的是 Command Prompt，终端右上角下拉菜单选择 PowerShell，再新建终端。

## 4. 创建虚拟环境并安装依赖

虚拟环境是项目专用的 Python 和依赖目录，不会上传到 GitHub。依赖是程序运行需要的外部软件包。

Windows：
```powershell
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r project/requirements.txt
```

如果安装的是 3.12，把第一行的 `-3.11` 换成 `-3.12`。

macOS：
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r project/requirements.txt
```

安装结束不应出现 ERROR。无需执行环境激活命令，也不用修改 PowerShell 执行策略。后面的命令都直接调用这个环境里的 Python。

在 VS Code 按 `Ctrl+Shift+P`（macOS 为 `Cmd+Shift+P`），搜索 `Python: Select Interpreter`，选择本项目 `.venv` 下的 Python。若没显示，选择输入解释器路径，指向 Windows 的 `.venv/Scripts/python.exe` 或 macOS 的 `.venv/bin/python`。

最后按 [项目运行说明](../project/README.md#运行起始模板) 启动服务；看到 `/health` 返回 `{"status":"ok"}` 就完成本周启动准备。

失败时看 [常见问题](troubleshooting.md)，保留报错，不需要整套重装。
