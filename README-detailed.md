# 棋间围棋（Qijian Go）

棋间围棋是一个用 Java 17（仅标准库）编写的 Windows 围棋桌面游戏：Swing 客户端通过 TCP 连接游戏服务端，支持邀请对局、观战、断线重连、棋谱回放，以及由 KataGo 提供的人机对弈。人机计算的算力在服务端，客户端只负责显示棋盘和提交操作。

![棋间围棋首页](src/go/client/assets/home-visual.png)

> [!IMPORTANT]
> **系统要求：Windows 10/11 x64。** 本项目提供的 `.bat` 启动器、KataGo 引擎和打包脚本都只针对 Windows；macOS、Linux、Windows ARM 和 32 位 Windows 没有一键包，也未做验证。
>
> **只有 Release 里的 `QijianGo-Windows-x64.zip` 自带 Java 运行时。** 本文件夹、客户端包、服务端包和源码构建都需要 **Java 17 或更高版本**；从源码构建或打包请安装 **JDK**（不是 JRE）。人机对弈还需要服务端电脑有支持 OpenCL 的显卡和驱动，以及约 1.3 GB 的模型。安装方法见 [3. 安装 JDK 17](#3-安装-jdk-17) 和 [9. 人机对弈与模型](#9-人机对弈与模型)。

**最短路径：** 如果你拿到的是本文件夹，并且里面已有 `dist/qijian-client.jar`、`dist/qijian-server.jar`，安装 Java 17+ → 双击 `启动本机两端测试.bat` → 输入昵称登录 → 点击入口页连接；结束时运行 `停止本机测试服务.bat`。从 GitHub 下载的纯源码要先按第 10 节构建。详细步骤见 [4. 直接运行本文件夹](#4-直接运行本文件夹)。

**命令的执行位置：** 下文没有特别说明时，命令都在项目根目录（本 README 所在目录）执行。快速打开：在文件资源管理器地址栏输入 `powershell` 回车；或按住 Shift 右键 → **在此处打开 PowerShell 窗口**（Windows 11 为 **在终端中打开**）。

## 本文导航

- [1. 选择使用方式](#1-选择使用方式)
- [2. 环境要求](#2-环境要求)
- [3. 安装 JDK 17](#3-安装-jdk-17)
- [4. 直接运行本文件夹](#4-直接运行本文件夹)
- [5. 免安装完整包](#5-免安装完整包)
- [6. 客户端包](#6-客户端包)
- [7. 服务端包](#7-服务端包)
- [8. 局域网联机](#8-局域网联机)
- [9. 人机对弈与模型](#9-人机对弈与模型)
- [10. 源码构建](#10-源码构建)
- [11. 构建发布包](#11-构建发布包)
- [12. 目录结构](#12-目录结构)
- [13. 常见问题](#13-常见问题)
- [14. 安全与许可](#14-安全与许可)
- [15. 版本与反馈](#15-版本与反馈)

## 1. 选择使用方式

先确认你手里是哪一个文件，再按对应章节操作。不要混用不同包的启动脚本。

如果这个文件夹就是发布目录，分发时请保留 `dist/`、`katago/`、`config/`、`scripts/` 和所有 `.bat`/`.ps1`。如果里面已有 `runtime/`，也一并保留，对方双击即可运行；没有 `runtime/` 时，对方需要安装 Java 17+（第 3 节）后按第 4 节运行。想让对方完全免安装，发布 `QijianGo-Windows-x64.zip`。

| 你拿到的是 | 需要安装 | 启动方式 | 适合 |
| --- | --- | --- | --- |
| 本文件夹（含 `dist/`、`katago/`） | Java 17+ | 双击 `启动本机两端测试.bat` | 本机试玩、开发、制作发布包 |
| `QijianGo-Windows-x64.zip` | 无 | 双击 `开始游戏.bat` | 玩家，免安装 |
| `qijian-two-tier-client.zip` | Java 17+ | 双击 `启动游戏.bat` | 加入别人已经开好的服务器 |
| `qijian-two-tier-server.zip` | Java 17+；人机另需 OpenCL 和模型 | 双击 `启动服务器.bat` | 给局域网开服 |
| GitHub 源码 | JDK 17+ | 运行 `build.ps1` | 修改代码、自己构建 |

> [!NOTE]
> 从 GitHub 克隆或下载的**源码**默认不含 `dist/`、`katago/engine/`、`katago/models/`、`runtime/`，这些目录被 `.gitignore` 排除。源码需要先构建（第 10 节），人机模型需要单独安装（第 9 节）。本发布文件夹如果已经带有这些目录，就可以直接按第 4 节运行。

## 2. 环境要求

| 项目 | 要求 | 适用场景 | 说明 |
| --- | --- | --- | --- |
| 操作系统 | Windows 10/11 x64 | 全部 | 不支持 32 位、Windows ARM、macOS、Linux |
| PowerShell | 5.1 或更高 | 全部脚本 | Windows 10/11 自带；`.bat` 会自动调用 |
| Java | 17 或更高 | 本文件夹、分端包、源码 | 运行需要 `java.exe`；源码构建还需要 `javac.exe`（即 JDK） |
| Python | 3.8 或更高 | 仅制作便携完整包 | 普通玩家和开服不需要 |
| 显卡驱动 | 支持 OpenCL 的驱动 | 人机对弈 | 引擎是 KataGo OpenCL 版；没有独显也可用核显，但会更慢 |
| 内存 | 4 GB 以上 | 全部 | 人机对弈建议 8 GB 以上 |
| 磁盘 | 5 GB 以上空闲 | 人机、便携包 | 四个模型约 1.3 GB；便携包解压后约 1.4 GB |
| 网络端口 | TCP 9528 | 局域网联机 | 可在 `config/server.properties` 中修改 |

> [!WARNING]
> **源码构建和打包必须安装 JDK 17+。** 只安装 JRE 可以运行已经构建好的分端包和本文件夹里的 JAR，但无法从源码编译。本项目推荐直接安装 JDK。
>
> 安装完成后必须**关闭所有 PowerShell 窗口再重新打开**，否则旧窗口不会读到新的 `PATH`/`JAVA_HOME`。这是“明明装了 Java 却提示找不到”的最常见原因。

## 3. 安装 JDK 17

### 3.1 先检查是否已经安装

在任意 PowerShell 窗口执行：

```powershell
java -version
javac -version
```

如果两条命令都能输出版本号（`17`、`21` 或更高），可以跳到下一节。如果 `java` 有输出但 `javac` 找不到，可能是装成了 JRE，或 JDK 的 `bin` 没有加入 `PATH`；源码构建必须能运行 `javac`。

期望输出类似：

```text
openjdk version "17.0.13" 2024-10-15
OpenJDK Runtime Environment Temurin-17.0.13+11 (build 17.0.13+11)
javac 17.0.13
```

### 3.2 用 winget 安装（推荐）

Windows 10/11 通常自带 `winget`。在 PowerShell 中执行：

```powershell
winget install --id EclipseAdoptium.Temurin.17.JDK -e --accept-source-agreements --accept-package-agreements
```

安装完成后，**新开一个 PowerShell 窗口**，再执行：

```powershell
java -version
javac -version
```

如果提示找不到 `winget`，说明系统没有安装“应用安装程序”，请改用 3.3 的手动安装。

### 3.3 手动下载安装

1. 打开 <https://adoptium.net/temurin/releases/?version=17>。
2. 选择 **Windows x64**、**JDK 17**、`.msi` 安装包。
3. 安装时勾选 **Set JAVA_HOME variable** 和 **Add to PATH**。
4. 关闭所有 PowerShell 窗口，重新打开，执行 `java -version` 确认。

也可以使用 Microsoft Build of OpenJDK：<https://learn.microsoft.com/java/openjdk/download>。

### 3.4 安装后仍然提示找不到 Java

先确认安装目录。Adoptium 默认在 `C:\Program Files\Eclipse Adoptium\`。如果确实已安装但没有加入环境变量，可执行下面的命令（只需执行一次），然后重开 PowerShell：

```powershell
$jdk = Get-ChildItem 'C:\Program Files\Eclipse Adoptium' -Directory -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -like 'jdk-*' } |
    Sort-Object Name -Descending |
    Select-Object -First 1
if (-not $jdk) { throw '没有找到 JDK，请确认安装路径，或手动设置 JAVA_HOME。' }
[Environment]::SetEnvironmentVariable('JAVA_HOME', $jdk.FullName, 'User')
[Environment]::SetEnvironmentVariable('Path', "$($jdk.FullName)\bin;" + [Environment]::GetEnvironmentVariable('Path', 'User'), 'User')
"JAVA_HOME=$($jdk.FullName)"
```

也可以手工设置：**系统属性 → 高级 → 环境变量 → 新建 `JAVA_HOME`**，值为 JDK 安装目录；再编辑 `Path`，加入 `%JAVA_HOME%\bin`。

### 3.5 脚本查找 Java 的顺序

项目里的 `scripts/runtime.ps1` 会按以下顺序查找 `java.exe`/`javac.exe`，找到第一个就使用：

1. 项目根目录 `runtime\bin\`（便携完整包自带）
2. `%JAVA_HOME%\bin\`
3. 项目根目录 `.tools\<任意 JDK>\bin\`
4. 上一级目录 `.tools\<任意 JDK>\bin\`
5. 系统 `PATH`

因此，如果项目里放了 `runtime`，它会优先于系统 Java；这也是便携包不需要安装 Java 的原因。

## 4. 直接运行本文件夹

适用于：你拿到的是整个 `qijian-go` 文件夹，且其中已经有 `dist/qijian-client.jar` 和 `dist/qijian-server.jar`。`katago/` 里有引擎和模型才能人机对弈；没有也不影响真人对弈。

1. 按第 3 节安装 Java 17+（推荐 JDK），并确认 `java -version` 正常。
2. 打开项目文件夹。应能看到 `启动本机两端测试.bat`、`dist`、`config` 等；人机对弈还需要 `katago`。
3. 双击 **`启动本机两端测试.bat`**。名字里有“测试”，但它就是本机的双端启动器，正式试玩也用它。
4. 脚本会依次完成：启动隐藏的服务端（`127.0.0.1:9528`）→ 等待端口就绪 → 打开客户端窗口。控制台会显示类似：

   ```text
   Starting integrated server (PID 12345) ...
   Local server ready: 127.0.0.1:9528
   Client opened. Log in, then click the entrance screen to connect.
   ```

5. 在客户端输入 1–16 个字符的昵称 → 点击 **登录** → 在入口页点击屏幕（或按 Enter/空格）连接服务器 → 进入大厅。
6. 再双击一次 **`启动本机两端测试.bat`**，会复用正在运行的服务端并打开第二个客户端，可用于双人试玩。服务端已在运行时，也可以双击 **`启动游戏.bat`** 只打开一个客户端。
7. 结束时先关闭客户端窗口，再双击 **`停止本机测试服务.bat`**。它只停止服务端和 KataGo 子进程，不会关闭客户端。

命令行等价操作（在项目根目录打开 PowerShell 后执行）：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start-local.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\stop-local.ps1
```

常用参数：

```powershell
# 只启动服务端，不打开客户端
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start-local.ps1 -NoClient

# 换一个端口，避免 9528 被占用
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start-local.ps1 -Port 9538
```

改端口后，后续打开的客户端也要使用同一端口；`start-local.ps1` 会把地址写入 `config/local-test.properties` 并传给客户端。

日志和状态文件：

| 文件 | 内容 |
| --- | --- |
| `logs/local-test-server.json` | 本机服务端的进程号、端口、Java 路径 |
| `logs/local-test-server-console.log` | 服务端标准输出 |
| `logs/local-test-server-errors.log` | 服务端错误输出 |

> [!TIP]
> 直接双击 `.ps1` 可能被 PowerShell 执行策略拦截。请优先双击 `.bat`，或使用上面的 `powershell.exe -ExecutionPolicy Bypass -File ...` 写法。

## 5. 免安装完整包

适用于：只想最快玩到游戏，不想安装 Java。

1. 打开 <https://github.com/HSJcumt/qijian-go/releases/latest>，下载 **`QijianGo-Windows-x64.zip`**（约 1.4 GB）。
2. 可选校验（在下载目录执行；下载慢或担心中断时建议做）：

   ```powershell
   Get-FileHash .\QijianGo-Windows-x64.zip -Algorithm SHA256
   ```

   把输出的 `Hash` 与 Release 附件 `SHA256SUMS.txt` 中的值比较。`v1.0.0` 的完整包 SHA-256 为：

   ```text
   cf902cd752f13566c6be38b31bda108f60fb659670ecb97e524b96e18aa51e2d
   ```

   其他版本以对应 Release 的 `SHA256SUMS.txt` 为准。

3. 把 ZIP **完整解压**到可写目录，例如 `D:\Games\QijianGo`。不要只把 `.bat` 拖出来，也不要直接在压缩包里双击；`runtime`、`katago`、`dist`、`config`、`scripts` 必须保持同级。
4. 进入解压后的 `QijianGo` 文件夹，双击 **`开始游戏.bat`**。
5. 首次启动时 Windows 防火墙可能询问是否允许访问网络。仅在本机玩可以取消；要让局域网其他电脑连入，请勾选 **专用网络** 并允许。
6. 等待客户端窗口出现。服务端在后台运行，日志写在 `logs\`。
7. 结束时先关闭客户端窗口，再双击 **`关闭本机服务.bat`**，避免 9528 端口一直被占用。

目录结构大致如下：

```text
QijianGo\
├─ 开始游戏.bat          # 启动本机服务端 + 客户端
├─ 关闭本机服务.bat      # 停止本机服务端
├─ runtime\              # 自带 Java 运行时
├─ dist\                 # qijian-client.jar、qijian-server.jar
├─ katago\               # 引擎、gtp.cfg、四个模型
├─ config\               # 服务端配置
├─ scripts\              # runtime.ps1
├─ start-local.ps1
├─ stop-local.ps1
└─ logs\                 # 首次运行后生成
```

人机对弈需要服务端电脑有支持 OpenCL 的显卡和驱动。模型已经包含在完整包中，但首次加载/调优可能需要几分钟，之后会快很多。

如果 Windows SmartScreen 提示“已保护你的电脑”，点击 **更多信息 → 仍要运行**。如果双击后窗口一闪而过，请按第 13 节排查。

## 6. 客户端包

适用于：朋友已经开好服务器，你只想加入。

1. 下载 **`qijian-two-tier-client.zip`**（约 16 MB）。
2. 按第 3 节安装 Java 17+（推荐 JDK）。
3. 完整解压，进入 `go-game-two-tier` 文件夹，双击 **`启动游戏.bat`**。
4. 在登录页输入昵称，点击 **登录**，进入入口页。
5. 在入口页右上角点击 **配置服务器地址**。
6. 在 **服务器地址** 中填服务器电脑的 IP 或域名；在 **端口** 中填 `9528`（或服主指定的端口）。地址只填 IP/域名，不要带 `http://`，也不要把端口写进地址栏。
7. 点击 **保存并连接**。连接成功后进入大厅；如果失败，入口页会显示“未连接服务器”等提示。
8. 在大厅等待其他玩家邀请，或点击正在对局的玩家 **对局中观战**。邀请与开局流程见第 8.6 节。

配置文件与数据位置：

| 路径 | 内容 |
| --- | --- |
| `config/client.properties` | 服务器地址和端口；在界面修改后会自动写回 |
| `data/client.properties` | 本机玩家昵称、头像、战绩、重连令牌 |
| `records/client/` | 自动保存的棋谱（`.gogame`） |

默认地址是 `127.0.0.1:9528`，只适合客户端和服务端在同一台电脑时使用。跨电脑联机请先看第 8 节。

## 7. 服务端包

适用于：在自己的电脑上开服，让局域网内的其他玩家连接。

1. 下载 **`qijian-two-tier-server.zip`**。
2. 按第 3 节安装 Java 17+（推荐 JDK）。
3. 完整解压，进入 `go-game-two-tier` 文件夹。要提供人机对弈，先按第 9 节安装模型；只玩真人对弈可以跳过。
4. 双击 **`启动服务器.bat`**，保持窗口开启。默认监听 `0.0.0.0:9528`，控制台会显示：

   ```text
   GO server listening on /0.0.0.0:9528
   ```

5. 首次启动时允许 Windows 防火墙的 **专用网络** 访问；否则其他电脑连不上。
6. 在本机验证：

   ```powershell
   Test-NetConnection -ComputerName 127.0.0.1 -Port 9528
   ```

   看到 `TcpTestSucceeded : True` 即表示服务端已监听。

7. 把本机的局域网 IPv4 地址和端口 `9528` 告诉玩家，让他们按第 6 节填写。
8. 结束服务：在服务器窗口按 `Ctrl+C`，或直接关闭窗口。服务端会同时结束 KataGo 子进程。

服务端相关文件：

| 路径 | 内容 |
| --- | --- |
| `config/server.properties` | 监听地址、端口、KataGo 目录 |
| `records/server/` | 服务端保存的棋谱 |
| `katago/logs/` | KataGo 运行日志 |
| `katago/data/` | KataGo 调优缓存 |
| `logs/` | 只有用 `start-local.ps1` 启动时才会生成 |

修改端口或监听地址：

```ini
# config/server.properties
listen.host=0.0.0.0
listen.port=9538
katago.home=katago
```

`0.0.0.0` 表示允许局域网连接；只允许本机时改成 `127.0.0.1`。也可以不改配置文件，直接用命令行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\run.ps1 server -Port 9538 -BindAddress 0.0.0.0
```

只玩真人对弈时，服务端不需要模型和显卡；客户端也不需要。人机对弈的算力全部在服务端。

## 8. 局域网联机

目标：服务端电脑开服，另一台电脑的客户端通过局域网连入。

### 8.1 服务端准备

1. 服务端按第 7 节启动，确认监听地址是 `0.0.0.0`。
2. 确认服务端和客户端在**同一个局域网/同一网段**，例如都在 `192.168.1.x`。
3. 在服务端电脑上允许 TCP 9528 入站。

### 8.2 找到服务端 IP

在服务端电脑打开 PowerShell，执行：

```powershell
ipconfig
```

找到当前 Wi-Fi 或以太网适配器的 **IPv4 地址**，例如 `192.168.1.23`。不要使用 `127.0.0.1`、`169.254.x.x` 或虚拟网卡地址。

也可以只列出候选地址：

```powershell
Get-NetIPAddress -AddressFamily IPv4 |
    Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' } |
    Select-Object InterfaceAlias, IPAddress
```

### 8.3 放行防火墙端口

首次启动服务器时，Windows 通常会弹出防火墙提示，勾选 **专用网络** 并允许即可。

如果没有弹窗，或客户端仍然连不上，在**管理员 PowerShell** 中执行：

```powershell
New-NetFirewallRule -DisplayName "Qijian Go TCP 9528" -Direction Inbound -Protocol TCP -LocalPort 9528 -Action Allow -Profile Private
```

- 必须用管理员身份打开 PowerShell（右键 → 以管理员身份运行）。
- 如果当前网络被 Windows 识别为“公用网络”，上面的规则不会生效；把网络改为“专用”，或把 `-Profile Private` 改成 `-Profile Any`。
- 如果改了服务端端口，把命令里的 `-LocalPort 9528` 也改成实际端口。
- 删除规则：

  ```powershell
  Remove-NetFirewallRule -DisplayName "Qijian Go TCP 9528"
  ```

### 8.4 从客户端电脑测试

在客户端电脑执行（把 IP 换成实际值）：

```powershell
Test-NetConnection -ComputerName 192.168.1.23 -Port 9528
```

期望结果包含：

```text
TcpTestSucceeded : True
```

如果是 `False`，按顺序检查：服务端是否在运行、地址是否写错、防火墙是否放行、两台电脑是否在同一网段、路由器是否开启了访客网络/AP 隔离。

### 8.5 客户端填写地址

在客户端入口页点击 **配置服务器地址**，填写服务端 IP 和端口 `9528`，点击 **保存并连接**。成功后进入大厅。

跨公网联机需要路由器把 TCP 9528 映射到服务端电脑，并可能需要动态 DNS。注意：当前协议是**明文 TCP，没有密码认证**，不建议直接把端口暴露到公网；优先使用 Tailscale、ZeroTier、WireGuard 等组网工具，或只在可信局域网内使用。

### 8.6 开始一局真人对局

1. 两名玩家用不同昵称登录同一台服务器，并都进入大厅。
2. 其中一人在在线列表找到对方，点击右侧的 **邀请**。
3. 对方收到“某某邀请你对弈，是否接受？”的确认框，点击确定后进入房间。
4. 双方都点击 **准备开始**。两人都准备后对局开始；邀请者执黑，棋盘为 19 路。
5. 对局中点击棋盘交叉点落子；右侧有 **停一手**、**认输**、**悔棋**。双方连续停一手进入复核；人机对局可以点目，确认结果后结束。
6. 其他玩家在大厅点击正在进行对局的玩家右侧 **对局中观战**，即可观战；观战者不能落子、悔棋或确认结算。
7. 对局中如果一方断线，服务端默认保留席位 60 秒；在 60 秒内用同一昵称重新登录并回到原房间可以恢复对局，超时则判负。

### 8.7 棋谱回放

对局结束后，客户端会自动把棋谱保存到 `records/client/`（服务端同时保存到 `records/server/`）。在大厅点击 **棋谱回放**，选择棋谱即可逐手前进。

如果你拿到的是带 `samples/` 的完整工程，可以把 `samples/9路示例.gogame` 复制到 `records/client/`，再打开棋谱回放。示例是 9 路棋谱，用来验证回放功能；新建对局目前是 19 路。

## 9. 人机对弈与模型

### 9.1 算力在哪里

人机对弈由**服务端**调用 KataGo 完成：

- 便携完整包：服务端和客户端在同一台电脑，所以本机需要 OpenCL 显卡和模型。
- 局域网分端包：模型、显卡和引擎只需要装在**服务端电脑**；玩家客户端不需要显卡，也不需要模型。

没有模型时，真人对弈、观战、棋谱回放都能正常使用，只是“人机练习”不可用。

### 9.2 模型清单

模型放在 `katago/models/`，引擎放在 `katago/engine/katago.exe`，规则配置是 `katago/gtp.cfg`。

| 文件 | 大小 | 用途 |
| --- | --- | --- |
| `kata1-b18c384nbt-s9996604416-d4316597426.bin.gz` | 约 93 MB | B18，小型模型 |
| `kata1-b28c512nbt-s13255194368-d5935380940.bin.gz` | 约 259 MB | B28，中型模型 |
| `kata1-zhizi-b40c768nbt-s11472M-d5982M.bin.gz` | 约 823 MB | B40，大型模型 |
| `b18c384nbt-humanv0.bin.gz` | 约 95 MB | Human SL，人类棋风策略 |

四个文件合计约 1.3 GB。`katago/gtp.cfg` 必须保留，里面固定了与程序一致的规则（位置超级劫、面积计分、禁止自杀等）。

### 9.3 安装模型

在服务端项目根目录执行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\setup-katago.ps1 -Models All
```

也可以双击 **`安装KataGo模型.bat`**（它等价于 `-Models All`）。

脚本会：

- 如果缺少引擎，从 KataGo 官方 GitHub Release 下载 OpenCL 版 Windows x64 引擎并解压到 `katago/engine/`；
- 从 `media.katagotraining.org` 下载四个模型到 `katago/models/`；
- 已存在的文件会跳过，可安全重复运行；
- 对 Human 模型校验 SHA-256，对引擎使用 GitHub API 提供的摘要（如果有）。

安装需要联网访问 GitHub 和 `media.katagotraining.org`，下载约 1.3 GB。下载中断后重新运行即可。如果脚本在获取 GitHub Release 信息时失败，通常是网络或限流；稍后重试，或按 9.4 手动复制引擎和模型。

> [!WARNING]
> **人机对弈需要支持 OpenCL 的显卡和驱动。** 脚本下载的是 KataGo OpenCL 版，不需要 CUDA/cuDNN，但显卡驱动必须提供 OpenCL 支持。没有 OpenCL 设备时，引擎启动会失败，人机对局会报错；这不影响真人对弈。

也可以只安装部分模型：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\setup-katago.ps1 -Models Small
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\setup-katago.ps1 -Models Medium
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\setup-katago.ps1 -Models Large
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\setup-katago.ps1 -Models Human
```

注意：参数是**单个模型**，不是“难度套餐”。只装 `Small` 不会自动带上 Human 模型，业余档仍不可用；职业档还缺 `Medium`，超人类缺 `Large`。想省事就直接用 `-Models All`。

### 9.4 离线安装或手动复制

如果服务端不能联网，可以在另一台电脑装好后，把整个 `katago` 文件夹复制到服务端的项目根目录，保持以下结构：

```text
katago\
├─ gtp.cfg
├─ engine\
│  └─ katago.exe        # 以及同目录的 DLL
└─ models\
   ├─ kata1-b18c384nbt-s9996604416-d4316597426.bin.gz
   ├─ kata1-b28c512nbt-s13255194368-d5935380940.bin.gz
   ├─ kata1-zhizi-b40c768nbt-s11472M-d5982M.bin.gz
   └─ b18c384nbt-humanv0.bin.gz
```

也可以从便携完整包 `QijianGo-Windows-x64.zip` 中直接取 `katago` 目录。复制后重启服务端即可。

### 9.5 难度与模型对应关系

| 界面上的难度 | 使用模型 | 至少需要安装 |
| --- | --- | --- |
| 业余1–3段 | B18 + Human | `Small` + `Human` |
| 业余4–6段 | B18 + Human | `Small` + `Human` |
| 业余7–9段 | B18 + Human | `Small` + `Human` |
| 职业级 | B28 + Human | `Medium` + `Human` |
| 超人类棋力 | B40 | `Large` |

想五档全开，使用 `-Models All`。如果只想体验超人类棋力，只装 `Large` 也可以。

### 9.6 验证模型是否可用

查看文件：

```powershell
Get-ChildItem .\katago\engine\katago.exe, .\katago\models\*.bin.gz |
    Select-Object Name, @{n = 'MB'; e = { [math]::Round($_.Length / 1MB, 1) } }
```

应能看到 `katago.exe` 和至少一个 `.bin.gz`。然后启动服务端和客户端，在大厅点击 **人机练习**：缺少引擎、模型或 Human 模型时，对应难度会显示“暂不可用”并禁用。如果难度可选、但进入对局后模型准备失败，优先检查显卡驱动是否支持 OpenCL。

首次加载模型时，KataGo 需要做 OpenCL 调优，可能等待几分钟；之后再启动会明显变快。运行日志在 `katago/logs/`。

## 10. 源码构建

### 10.1 获取源码

如果已经拿到本文件夹，可以跳过这一步。否则：

```powershell
git clone https://github.com/HSJcumt/qijian-go.git
cd qijian-go
```

没有安装 Git 时，在 GitHub 页面点击 **Code → Download ZIP**，解压后在文件夹中打开 PowerShell。

### 10.2 编译并运行回归测试

在项目根目录执行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build.ps1 -Test
```

这条命令会：

1. 用 `javac --release 17` 编译 `src/` 下的全部源码；
2. 生成 `dist/qijian-client.jar` 和 `dist/qijian-server.jar`；
3. 编译并运行 `test/` 下的回归测试。

首次运行约 1–3 分钟。回归测试使用模拟引擎，不需要模型或显卡。成功时最后几行类似：

```text
PASS: 70 core checks plus adapter, architecture, undo, entry,
      page navigation and AI timing checks plus embedded model
      integration checks.
Built two-tier client and integrated server.
```

只编译、不跑测试：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build.ps1
```

### 10.3 运行

```powershell
# 启动本机服务端 + 客户端（同第 4 节）
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start-local.ps1

# 只启动服务端
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\run.ps1 server

# 只启动客户端；可重复执行以打开多个客户端
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\run.ps1 client

# 停止本机测试服务端
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\stop-local.ps1
```

也可以直接调用 JAR（必须在项目根目录执行，否则找不到 `config/`、`katago/`、`records/`）：

```powershell
java.exe "-Dfile.encoding=UTF-8" -jar .\dist\qijian-server.jar 9528 0.0.0.0
java.exe "-Dfile.encoding=UTF-8" -jar .\dist\qijian-client.jar
```

服务端参数依次是 `[端口] [绑定地址]`。客户端可以用 `-Dgo.client.config=<路径>` 指定另一份服务器配置；`start-local.ps1` 就是这么把 `config/local-test.properties` 传给客户端的。

### 10.4 产物与测试输出

| 路径 | 内容 |
| --- | --- |
| `dist/qijian-client.jar` | 客户端，包含界面资源和难度元数据，不含 KataGo 适配类 |
| `dist/qijian-server.jar` | 服务端，包含规则、网络、AI 适配和模型调度 |
| `build/classes/` | 全量编译输出 |
| `build/test-classes/` | 测试编译输出 |
| `build/test-output/` | 测试截图与模拟引擎日志 |

修改代码后重新运行 `build.ps1 -Test`。如果旧的 JAR 正在运行，脚本会生成带时间戳的新 JAR，避免覆盖正在使用的文件。

### 10.5 开发与验收文档

- 开发规格：`skills/qijian-go-dev/SKILL.md`
- 功能验收规格：`skills/qijian-go-test/SKILL.md`
- CI：`.github/workflows/build.yml`（Windows + Temurin 17，执行构建和分端打包）

## 11. 构建发布包

### 11.1 生成两个分发包

在项目根目录先构建，再打包：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build.ps1 -Test
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\package.ps1 -Side all
```

输出：

```text
dist\packages\qijian-two-tier-client.zip
dist\packages\qijian-two-tier-server.zip
```

| 包 | 主要内容 | 大约大小 |
| --- | --- | --- |
| 客户端包 | `qijian-client.jar`、`run.ps1`、`启动游戏.bat`、客户端使用说明、`config/client.properties` | 约 16 MB |
| 服务端包 | `qijian-server.jar`、`run.ps1`、`启动服务器.bat`、模型安装脚本、服务端使用说明、`config/server.properties`、`katago/gtp.cfg`、许可文件、引擎（如果本地有） | 约 0.1–7 MB |

服务端包默认**不包含模型权重**；加 `-IncludeModels` 才会把 `katago/models/*.bin.gz` 打进包（体积增加约 1.3 GB）。客户端包不包含模型服务、权重和 `KataGoEngine*.class`。

常用参数：

```powershell
# 只打客户端包，并预设服务器地址
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\package.ps1 -Side client -ServerHost 192.168.1.23 -ServerPort 9528

# 只打服务端包，并带上模型
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\package.ps1 -Side server -IncludeModels

# 输出到别的目录
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\package.ps1 -Side all -OutputDirectory .\release
```

`-ServerHost` 只接受主机名或 IPv4 地址，不能带 `http://`、路径、端口；端口用 `-ServerPort` 指定。它只影响客户端包，对服务端包无效。

### 11.2 生成校验值

```powershell
Get-FileHash .\dist\packages\*.zip -Algorithm SHA256 | Format-Table Hash, Path -AutoSize
```

生成 `SHA256SUMS.txt`（与 Release 附件格式一致，可作为发布校验文件）：

```powershell
Get-ChildItem .\dist\packages\*.zip | ForEach-Object {
    "$((Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower())  $($_.Name)"
} | Set-Content .\dist\packages\SHA256SUMS.txt -Encoding ascii
```

### 11.3 制作便携完整包（可选，维护者）

便携包 = 客户端 JAR + 服务端 JAR + Java 运行时 + KataGo 引擎 + 四个模型 + 启动脚本。需要 **Python 3.8+**，并且已经完成模型安装。

> [!IMPORTANT]
> 这一步只给发布者使用。普通玩家和开服不需要 Python；只需要 Java 17+（推荐 JDK；开服人机还需要 OpenCL 和模型）。

1. 先构建 JAR：

   ```powershell
   powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build.ps1 -Test
   ```

2. 生成精简 Java 运行时（推荐，约 70–80 MB）：

   ```powershell
   & "$env:JAVA_HOME\bin\jlink.exe" --add-modules java.desktop --output runtime --strip-debug --no-header-files --no-man-pages
   ```

   如果 `runtime` 已存在，`jlink` 会报错，请先改名或删除。命令执行后应存在 `runtime\bin\java.exe` 和 `runtime\bin\javaw.exe`。如果提示 `JAVA_HOME` 为空，先按第 3.4 节设置，或把命令中的 `$env:JAVA_HOME` 换成 JDK 安装目录。不使用 `jlink` 也可以把完整 JDK 的内容复制到 `runtime`（确保 `runtime\bin\java.exe` 存在），但 ZIP 会大很多。

3. 确认引擎和四个模型齐全：

   ```powershell
   Get-ChildItem .\katago\engine\katago.exe, .\katago\models\*.bin.gz | Select-Object Name
   ```

4. 安装 Python（没有时）：

   ```powershell
   winget install --id Python.Python.3.12 -e --accept-source-agreements --accept-package-agreements
   ```

   新开 PowerShell，执行 `python --version` 确认。没有 `winget` 时，可从 <https://www.python.org/downloads/windows/> 下载 Python 3.8+ 安装包，安装时勾选 **Add python.exe to PATH**。

5. 生成 ZIP：

   ```powershell
   python scripts\package-portable.py --runtime runtime --katago katago --output dist\packages\QijianGo-Windows-x64.zip
   ```

6. 校验：

   ```powershell
   Get-FileHash .\dist\packages\QijianGo-Windows-x64.zip -Algorithm SHA256
   ```

输出 ZIP 的根目录是 `QijianGo/`，大小约 1.4 GB。脚本会检查 `runtime/bin/java.exe`、`runtime/bin/javaw.exe`、`katago/engine/katago.exe` 和四个固定文件名的模型；缺任何一个都会报 `FileNotFoundError`。

### 11.4 发布清单

1. 三个 ZIP：`qijian-two-tier-client.zip`、`qijian-two-tier-server.zip`、`QijianGo-Windows-x64.zip`；
2. `SHA256SUMS.txt`；
3. 在 Release 说明中写清楚每个包是否需要 Java、是否带模型、适用场景；
4. 保留 `katago/ENGINE-LICENSE.txt` 和 `katago/NETWORK-LICENSE.html`。

## 12. 目录结构

| 路径 | 内容 |
| --- | --- |
| `src/go/core/` | 棋局规则、状态、棋谱读写 |
| `src/go/net/` | TCP 协议帧、字段校验 |
| `src/go/server/` | 游戏服务端、房间、会话、结算 |
| `src/go/client/` | Swing 客户端、棋盘、页面组件、资源图片 |
| `src/go/ai/` | 难度定义、KataGo GTP 适配 |
| `src/go/model/` | 进程内模型队列、模型目录 |
| `test/go/` | 回归测试与界面/GPU 冒烟入口 |
| `samples/` | 示例棋谱（含 9 路棋谱） |
| `config/` | `server.properties`、`client.properties`、`local-test.properties` |
| `katago/` | `gtp.cfg`、`engine/`、`models/`、许可文件 |
| `scripts/` | `runtime.ps1`、`package-portable.py` |
| `dist/` | 构建产物 JAR；`dist/packages/` 为发布 ZIP |
| `build/` | 编译产物和测试输出（生成目录） |
| `data/`、`records/`、`logs/` | 运行后生成的玩家资料、棋谱、日志 |

源码仓库不跟踪 `dist/`、`runtime/`、`katago/engine/`、`katago/models/`、`data/`、`records/`、`logs/`。发布文件夹或便携包中才会带上这些内容。

## 13. 常见问题

### 13.1 双击 `.bat` 后窗口一闪而过

说明启动脚本报错后立即退出。在项目文件夹的地址栏输入 `powershell` 回车，然后手动执行对应的 `.ps1`，例如：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start-local.ps1
```

错误会留在窗口里。也可以查看 `logs/local-test-server-errors.log`。

### 13.2 提示“无法加载文件……因为在此系统上禁止运行脚本”

这是 PowerShell 执行策略，不是程序错误。用 `.bat` 启动，或使用带 `-ExecutionPolicy Bypass` 的命令。只在当前窗口临时放开：

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

不要为了这个把整个系统改成 `Unrestricted`。

如果文件是从浏览器下载的，Windows 还可能给它打上“来自其他电脑”的标记。右键 ZIP → **属性** → 勾选 **解除锁定** → 确定，再解压；已经解压的，可以在程序文件夹执行：

```powershell
Get-ChildItem -Recurse | Unblock-File
```

（`Unblock-File` 只清除安全标记，不会修改文件内容。）

### 13.3 提示找不到 Java / javac

按第 3 节安装 Java 17+（推荐 JDK），然后**新开** PowerShell。检查：

```powershell
Get-Command java
java -version
javac -version
```

项目也会在 `runtime\bin`、`%JAVA_HOME%\bin`、`.tools` 中查找 Java；如果这些都没有，才会用 `PATH`。

### 13.4 端口 9528 被占用

查看占用进程：

```powershell
Get-NetTCPConnection -LocalPort 9528 -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess
```

或：

```cmd
netstat -ano | findstr ":9528"
```

先停止旧的客户端/服务端。仍无法释放时，换端口启动：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\run.ps1 server -Port 9538
```

并让客户端把端口改成 `9538`；如果用 `start-local.ps1`，加 `-Port 9538`。

### 13.5 客户端连不上服务器

按顺序检查：

1. 服务端窗口是否还在，是否显示 `GO server listening`；
2. 服务端是否监听 `0.0.0.0`，而不是只监听 `127.0.0.1`；
3. 客户端填的是否是服务端的局域网 IPv4，而不是 `127.0.0.1`；
4. 防火墙是否放行 TCP 9528（第 8.3 节）；
5. 用 `Test-NetConnection -ComputerName (Read-Host "输入服务端 IP") -Port 9528` 测试；
6. 两台电脑是否在同一网段；访客 Wi-Fi、AP 隔离、VPN 都可能导致不通。

### 13.6 人机练习不可用或难度是灰色

依次检查：

1. 服务端是否装有 `katago/engine/katago.exe`；
2. 对应模型是否在 `katago/models/`，文件名是否完全一致；
3. 业余/职业档还需要 `b18c384nbt-humanv0.bin.gz`；
4. 显卡驱动是否支持 OpenCL（如果难度可选但启动模型时报错，通常就是这一项）；
5. 客户端连的是不是这台服务端（人机算力在服务端，不在客户端）。

先运行 `安装KataGo模型.bat`，再重启服务端。

### 13.7 第一次人机对弈很慢

首次加载模型时 KataGo 要做 OpenCL 调优，等待几分钟是正常的；之后会快很多。大模型（B40）比 B18 慢，搜索预算也更高。不要在没有模型加载完成时反复点击。

### 13.8 控制台中文乱码

程序界面和文件都使用 UTF-8；乱码通常只出现在旧版控制台。可以执行：

```powershell
chcp 65001
```

或改用 Windows Terminal。乱码不影响棋盘和棋谱内容。

### 13.9 无法保存服务器地址、玩家资料或棋谱

程序需要在所在目录写入 `config/`、`data/`、`records/`。请把文件夹解压到可写位置，例如 `D:\Games\QijianGo`，不要放在 `C:\Program Files`、只读光盘、受保护的同步目录，或直接在压缩包内运行。

### 13.10 关闭客户端后服务端还在运行

这是正常设计：客户端和服务端是两个进程。双击 **`停止本机测试服务.bat`** / **`关闭本机服务.bat`**，或在任务管理器结束对应的 `java.exe`（确认路径是本程序目录，避免结束其他 Java 程序）。关闭服务端会同时结束 KataGo 子进程。

### 13.11 如何彻底删除

1. 停止服务端（`停止本机测试服务.bat` 或关闭服务器窗口）；
2. 删除整个程序文件夹；
3. 如果创建过防火墙规则，管理员 PowerShell 执行：

   ```powershell
   Remove-NetFirewallRule -DisplayName "Qijian Go TCP 9528"
   ```

程序没有安装器，也不会写入系统服务。

### 13.12 可以在 macOS / Linux 上运行吗

没有官方一键包。`.bat`、KataGo Windows 引擎和打包脚本都是 Windows 专用；源码中的 Java 部分理论上有移植可能，但未经测试，也不在支持范围内。请使用 Windows 10/11 x64。

## 14. 安全与许可

- **网络**：客户端和服务端之间是自定义的明文 TCP 协议，没有 TLS，也没有密码认证；身份由昵称和重连令牌维持。请只在可信局域网内使用。不要把 9528 直接暴露到公网；需要远程对弈时，优先用 Tailscale、ZeroTier、WireGuard 等组网工具。
- **权限**：服务端是唯一权威，客户端只提交落子、悔棋、结算等意图；观战者不能落子或确认结算；断线席位默认保留 60 秒。
- **本地数据**：玩家资料在 `data/`，棋谱在 `records/`，日志在 `logs/` 和 `katago/logs/`。程序本身不包含遥测或后台上报；只有你主动运行 `setup-katago.ps1` 时才会联网下载引擎和模型。
- **第三方组件**：KataGo 引擎许可见 [`katago/ENGINE-LICENSE.txt`](katago/ENGINE-LICENSE.txt)；官方网络权重的许可见 [`katago/NETWORK-LICENSE.html`](katago/NETWORK-LICENSE.html)。再分发便携包时请保留这两个文件。
- **项目许可**：本仓库目前没有附带项目级 `LICENSE` 文件；如需商用或再分发代码，请先联系作者确认。

## 15. 版本与反馈

当前版本：**v1.0.0**（2026-11-26）。

- 发布页：<https://github.com/HSJcumt/qijian-go/releases/latest>
- 问题反馈：<https://github.com/HSJcumt/qijian-go/issues>
- 源码仓库：<https://github.com/HSJcumt/qijian-go>

提交问题时，请附上：

1. Windows 版本（如 Windows 11 23H2 x64）；
2. `java -version` 的输出；
3. 你用的是哪个包、哪个启动方式；
4. 报错文本或截图；
5. `logs/` 中对应的日志（如果有）。

如果这份 README 仍有命令在你的电脑上跑不通，请把**完整的命令和报错**贴到 Issues，最好注明 Windows 版本和 Java 版本，方便定位。
