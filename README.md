# 校园活动报名系统学习仓库

这里保存每周讲义、练习和项目代码。我们会从一个能运行的小程序开始，逐步做出可以演示、测试并讲清楚的项目。

第一次上课，请打开 [第一课讲义](lessons/01-start.md)。课前准备纸笔，想一想最近独立写过的代码、哪里容易卡住，以及每周可以投入多久。工具没装好也能先上课。

课后按 [工具准备](guides/setup.md) 和 [Git 与 GitHub 入门](guides/git-github.md) 操作。需要 Git、VS Code、Python 和 GitHub 账号；仓库地址与写权限由老师提供。

## 在自己电脑上运行项目

先按 [工具准备](guides/setup.md) 安装 Git、VS Code 和 Python，再按 [Git 入门](guides/git-github.md) 克隆仓库。仓库是私有的，需要先接受老师的邀请。

### 1. 打开文件夹和终端

在 VS Code 选择“文件 → 打开文件夹”，打开克隆得到的 `campus-coaching` 文件夹。左侧应能看到 `README.md`、`project`、`lessons` 和 `homework`。

选择顶部“终端 → 新建终端”。下方出现输入命令的窗口；命令都在这里输入，不是在 Python 文件或浏览器地址栏输入。请使用对应系统的一组命令。

### 2. 第一次运行：创建环境、安装依赖

虚拟环境 `.venv` 用来保存这个项目使用的 Python 和依赖包，只需创建一次。

**Windows（PowerShell 终端）：**

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r project/requirements.txt
```

如果安装的是 Python 3.12，把第一行的 `-3.11` 换成 `-3.12`。等待安装完成、终端重新出现输入提示，且没有 `ERROR`，再继续。

**macOS：**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r project/requirements.txt
```

不用额外激活环境。安装失败时先看 [常见问题](guides/troubleshooting.md)，保留命令和报错，不需要反复重装。

### 3. 启动后端

后端是接收请求、处理规则的程序。在同一个终端运行下面的命令，并保持终端打开。

**Windows：**

```powershell
.venv\Scripts\python.exe -m uvicorn main:app --app-dir project --reload
```

**macOS：**

```bash
.venv/bin/python -m uvicorn main:app --app-dir project --reload
```

看到下面这行就表示服务开始运行。这是输出示例，不需要输入：

```text
Uvicorn running on http://127.0.0.1:8000
```

### 4. 在浏览器检查

打开 [启动检查页面](http://127.0.0.1:8000/health)，应看到：

```json
{"status":"ok"}
```

再打开 [接口测试页面](http://127.0.0.1:8000/docs)，展开 `GET /health`，点击 **Try it out → Execute**。看到状态码 `200` 和相同结果，就完成了第一次启动检查。API 是程序之间约定的请求入口；这个页面让我们不用先做网页，就可以测试接口。

目前只有启动检查接口，还没有活动页面、报名或取消功能。直接打开 `http://127.0.0.1:8000/` 显示 `Not Found` 是正常的。第二课会开始做 [活动查询接口](lessons/02-first-api.md)。

### 5. 停止与下次启动

停止时回到运行服务的终端，按 **Ctrl+C**，Windows 和 macOS 都一样。

下次打开同一个项目文件夹，先按 Git 指南同步更新，再执行第 3 步的启动命令即可。如果 `project/requirements.txt` 有更新，先重新执行第 2 步的依赖安装命令；不需要重新创建 `.venv`。

## 每周怎么学习

每周：先同步远程更新 → 看当周任务 → 自己尝试 → 检查结果 → 填作业记录 → 提交并推送。每周课后约 2–3 小时，具体安排见 [练习方法](guides/weekly-study.md)。

## 目录入口

| 入口 | 内容 |
| --- | --- |
| [lessons](lessons/README.md) | 每周课堂讲义与任务 |
| [exercises](exercises/README.md) | 小练习和检查程序 |
| [project](project/README.md) | 活动报名系统及启动方法 |
| [homework](homework/README.md) | 第一周作业、提交模板 |
| [guides](guides/README.md) | 工具、Git 和 AI 使用说明 |

