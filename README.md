# 棋间围棋 · Windows 使用指南

棋间围棋支持双人联机、观战、棋谱回放和 KataGo 人机对弈。第一次在自己的电脑上玩，下载 **QijianGo-Windows-x64.zip**，完整解压，进入 QijianGo 文件夹，双击 **开始游戏.bat** 即可。[下载发布包](https://github.com/HSJcumt/qijian-go/releases/latest)

## 从正确的文件夹打开 PowerShell

先解压 ZIP，再用文件资源管理器进入下表指定的文件夹。在**地址栏**输入 `powershell` 并回车，Windows PowerShell 就会以该文件夹为当前目录。下面每段命令都能单独复制。只运行与你手里的包对应的一节。

| 你拿到的文件 | 在哪里打开 PowerShell | 需要准备什么 |
| --- | --- | --- |
| 完整包 QijianGo-Windows-x64.zip | 含有 开始游戏.bat 的 QijianGo 文件夹 | 64 位 Windows，包内自带 Java |
| 客户端 qijian-two-tier-client.zip | 含有 启动游戏.bat 的 go-game-two-tier 文件夹 | 精简包需要 Java 17+。若该副本含有完整的 runtime 目录，可用包内 Java |
| 服务端 qijian-two-tier-server.zip | 含有 启动服务器.bat 的 go-game-two-tier 文件夹 | 精简包需要 Java 17+ |
| GitHub 源码 | 同时含有 build.ps1 和 src 的文件夹 | Windows 和 JDK 17+ |

想确认当前目录和文件，可以先运行：

```powershell
Get-Location
Get-ChildItem -Name
```

## 完整包 · 在本机玩

```powershell
& '.\开始游戏.bat'
```

脚本在本机启动服务端，再打开客户端。输入昵称登录，点击入口页进入大厅。玩完后关闭游戏窗口，再在同一目录运行：

```powershell
& '.\关闭本机服务.bat'
```

## 客户端 · 加入已有服务器

```powershell
& '.\启动游戏.bat'
```

登录后，在入口页右上角点击 **配置服务器地址**。服务器和客户端在同一台电脑时，地址填 `127.0.0.1`。两台电脑联机时，填服主提供的局域网 IPv4 地址。端口默认是 `9528`，最后点击 **保存并连接**。

## 服务端 · 给局域网玩家开服

```powershell
& '.\启动服务器.bat'
```

看到 `GO server listening` 后保持窗口开启。在服务端电脑另开一个 PowerShell，运行以下命令，找到正在使用的 Wi-Fi 或以太网的 IPv4 地址，将它和端口发给玩家。

```powershell
ipconfig
```

局域网联机需要服务端允许来自专用网络的 TCP 9528 入站连接。对局结束后，在服务器窗口按 Ctrl+C 停服。使用人机功能时，服务端还需要 OpenCL 设备、驱动和模型。精简服务端包可以通过下面的脚本下载引擎和模型：

```powershell
& '.\安装KataGo模型.bat'
```

## 源码 · 编译、测试和运行

在含有 `build.ps1` 的目录操作。先确认系统能找到 JDK 的运行程序和编译器，两条命令都应显示 17 或更高版本。如果提示找不到命令，安装 JDK 并将其 bin 目录加入 PATH，然后重新打开 PowerShell。

```powershell
java.exe -version
javac.exe -version
```

编译并运行回归测试。脚本中的网络测试会在本机建立 TCP 连接。成功时会看到 `PASS:` 和 `Built two-tier client and integrated server.`，客户端和服务端 JAR 位于 dist 目录。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\build.ps1' -Test
```

测试通过后，从同一目录启动本机游戏：

```powershell
& '.\启动本机两端测试.bat'
```

结束时先关闭客户端，再停止本机服务：

```powershell
& '.\停止本机测试服务.bat'
```

## 维护者 · 生成客户端包和服务端包

先完成上一节的构建，再执行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\package.ps1' -Side all
```

查看生成的两个 ZIP 及其 SHA-256 校验值：

```powershell
Get-FileHash -Path '.\dist\packages\qijian-two-tier-*.zip' -Algorithm SHA256
```

制作带 Java 和模型的完整包另有步骤，见[详细手册第 11.3 节](README-detailed.md#113-制作便携完整包可选维护者)。

## 如果命令报错

- **找不到脚本或无法识别命令**：运行 `Get-ChildItem -Name`。如果列表中没有命令里的文件，按上表进入正确的解压目录。PowerShell 调用当前目录的脚本需要保留文件名前的 `.\`。
- **提示禁止运行脚本**：启动游戏用本页的 BAT 命令。运行构建或打包脚本时，复制以 `powershell.exe -NoProfile` 开头的整行；其中的执行策略设置仅对本次启动的 PowerShell 进程生效。
- **Missing server JAR**：客户端包只需运行 `启动游戏.bat`。在源码目录测试双端时，先编译并确认生成了两个 JAR。
- **Port 9528 is already in use**：如果棋间服务端已经在本机运行，打开客户端连接它即可。若要单独测试另一份源码，可在源码目录运行下方命令改用 9538 端口。

```powershell
& '.\启动本机两端测试.bat' -Port 9538
```

模型选择、联机设置、源码结构和发布流程见[详细手册](README-detailed.md)。
