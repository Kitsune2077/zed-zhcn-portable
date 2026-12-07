# Zed 汉化版 for Windows / macOS

[![Build official upstream](https://github.com/Kitsune2077/zed-zhcn-portable/actions/workflows/build-official.yml/badge.svg)](https://github.com/Kitsune2077/zed-zhcn-portable/actions/workflows/build-official.yml)

用 GitHub Actions 自动编译的**简体中文 Zed 编辑器**，跟随官方版本自动构建。同一份官方源码 + 汉化，按平台出两种形态：

- **Windows（便携版）**：开箱即简体中文，所有数据都保存在程序目录的 `data` 文件夹内；每次发布提供**单文件 exe**、**ZIP 包**和**安装包**，三种形态都支持指向本仓库 Releases 的应用内更新。
- **macOS（Apple Silicon）**：标准的 `Zed.app` / DMG，同样预置中文、关闭遥测，但**不含便携化补丁**（配置和数据都在系统默认位置）；应用内更新指向本仓库 Releases，更新后仍是汉化版。

> 社区非官方构建，与 Zed Industries 无关。基于 GPL-3.0 协议的 Zed 官方源码与 [zed-i18n](https://github.com/LI-NA/zed-i18n) 汉化项目。

## 下载

到 [Releases](../../releases) 页面下载最新版本：

| 文件 | 说明 |
| --- | --- |
| `Zed-zhCN-<版本>-portable-x64.exe` | Windows 单文件版，下载后直接双击运行 |
| `Zed-zhCN-<版本>-portable-x64.zip` | Windows ZIP 版，解压后双击 `zed.exe`，首次启动自动生成预置中文配置 |
| `Zed-zhCN-<版本>-setup-x64.exe` | Windows 安装版，向导安装到用户目录（无需管理员权限），自动创建开始菜单快捷方式，带卸载程序 |
| `Zed-zhCN-<版本>-macos-arm64.dmg` | macOS Apple Silicon 版，打开后把 Zed 拖进"应用程序" |
| `*.sha256` | 校验和 |

> tag 不带后缀的 release（如 `v1.27.0`）来自官方源码管线（默认）；带 `-zhcn` 后缀（如 `v1.27.0-zhcn`）来自 zed-ZH_CN fork 兜底管线（手动，仅 Windows）。

## 使用

### Windows（便携版）

- **开箱中文，可切英文**：界面默认简体中文（`ui_locale: zh-CN`），在设置中搜索"显示语言 / Display Language"可切换为 English 或跟随系统；内置语言包只有中文和英文两种。
- **真正的便携**：首次启动自动在 `zed.exe` 所在目录创建 `data` 文件夹，配置、扩展、数据库、日志全部保存在内。删除 `data` 即完全重置，拷贝整个文件夹即可迁移到其他电脑。
- **两种用法**：单文件 exe / ZIP 版解压即用；也可以下载 `setup-x64.exe` 走传统安装流程——默认装到 `%LOCALAPPDATA%\Programs\Zed-zhCN`（用户目录，始终可写、无需管理员权限），创建开始菜单和可选桌面快捷方式，带卸载程序。安装版的数据同样保存在安装目录的 `data\`，卸载时会询问是否删除该文件夹。
- **升级**：应用会定期检查本仓库的新版本并提示，确认后在应用内下载安装——单文件、ZIP、安装版都会**原地更新所在目录的 `zed.exe`**，`data` 文件夹不受影响；也可以手动从 Releases 下载新版本覆盖 `zed.exe`。安装版也仍然可以直接运行新版 setup 覆盖安装，配置保留。
- **应用内更新**：更新包是本仓库 Release 里的 `setup-x64.exe`，但以 silent update 模式装回**当前 exe 所在目录**（单文件/ZIP 版也一样），新二进制先暂存在 `install\`，Zed 退出后由官方 `auto_update_helper` 完成替换（首次更新会在程序目录生成 `tools\auto_update_helper.exe`），所以更新时不用担心 exe 被占用。更新检查只认本仓库的 `manifest.json`，不会回落到官方英文版。可在设置里关闭。
- **老版本配置**：更早的版本预置的是 `auto_update: false`，`settings.json` 已存在时不会被改写——请第一次手动升级后在设置里打开"自动更新"（或删掉 `data\config\settings.json` 让它重新生成），之后的版本即可应用内更新。
- **只读目录回退**：若把 `zed.exe` 放进不可写的目录（如 `Program Files`），会自动回退到系统默认数据目录（`%LOCALAPPDATA%\Zed`），应用内更新也会因目录不可写而失败。
- **SmartScreen**：exe 未签名，首次运行如遇蓝色提示，点"更多信息"→"仍要运行"。

### macOS（Apple Silicon）

- **安装**：打开 DMG，把 Zed 拖进"应用程序"。这是标准的 `Zed.app`（最低系统版本与官方一致，macOS 12+），**不是便携版**：配置在 `~/.config/zed/`，扩展、数据库、日志在 `~/Library/Application Support/Zed/`，与官方版共用同一套目录。
- **首次打开**：app 没有 Developer ID 签名（只有 adhoc 签名），首次打开会提示"无法验证开发者"。右键 `Zed.app` 选"打开"，或在"系统设置 → 隐私与安全性"里点"仍要打开"；也可以在终端执行 `xattr -dr com.apple.quarantine /Applications/Zed.app`。
- **开箱中文，可切英文**：还没有配置文件时，首次启动会预置一份 `settings.json`——默认简体中文（`ui_locale: zh-CN`）、开启应用内更新（源为本仓库）、关闭遥测。内置语言包只有中文和英文两种。
- **已有的配置不会被覆盖**：如果之前装过官方版（或本汉化版的旧版本），已有的 `settings.json` 原样保留，界面语言和遥测沿用你现有的设置；想改成中文，在设置中搜索"Display Language / 显示语言"切换为"简体中文"。
- **应用内更新，走本仓库 Releases**：应用会定期检查本仓库的新版本并提示，确认后在应用内下载安装——下载本仓库的 DMG、替换 `/Applications/Zed.app`，与官方 Zed 的更新机制相同，只是源换成了本仓库，更新后仍是汉化版。可在设置里关闭；远程开发所需的 `zed-remote-server` 仍按版本号从官方服务器下载。更早的版本（更新被禁用的构建）收不到提示，请手动更新一次。
- **SSH 远程开发**：DMG 不含 `zed-remote-server`（与官方 DMG 相同），连接远程主机时按版本号从官方服务器下载，不受汉化影响。

## 工作原理

本仓库是"壳仓库"，**不含任何 Zed 源码**，只有两套构建工作流（默认 + 兜底）、一个失败自动重跑看门狗、两个构建脚本（便携补丁 + 语言裁剪）、一套 Inno Setup 安装包脚本和两份预置配置。默认发版跟随链：

```
zed-industries/zed(官方)             源码 tag,如 v1.27.0
      │  发布 stable(每 3~7 天)
      ▼
LI-NA/zed-i18n(汉化工具集,非 fork)   发布 vX.Y.Z-i18n.N,表示"官方 vX.Y.Z 的
      │  简体中文翻译已就绪"(0~1 天跟进,AI 翻译)
      ▼
zed-zhcn-portable(本仓库)            checkout 官方源码 → zed-i18n 生成 zh-CN
                                     语言包 + 注入语言设置
                                       ├─ Windows: 便携补丁 → cargo build
                                       └─ macOS:   预置配置补丁 → 官方 bundle-mac 打包
```

### 汉化机制（zed-i18n universal 模式）

[zed-i18n](https://github.com/LI-NA/zed-i18n) 不是 Zed 的 fork，而是独立的汉化工具集。本仓库使用它的 **universal 模式**（也是 zed-i18n 官方发版所用的模式）：

1. `generate-runtime-bundles` 把 `translations/zh-CN.json` 编译成运行时语言包，写入 `assets/locales/`（en-US 是源语言，不需要语言包，作为回退）；
2. `apply-universal` 在官方 Rust 源码中注入 `localization` crate、`ui_locale` 设置项和设置页里的语言下拉框；
3. 本仓库用 `scripts/limit_i18n_locales.py` 在构建前裁剪 zed-i18n 的 `config/locales.toml`，只保留 `en-US` 与 `zh-CN` 两种语言，其余语言不打包、也不出现在下拉框中。

翻译清单（`manifest/ui-strings.json`）记录每个字符串在源码中的精确字节位置，`apply-universal` 时任何位置对不上都会**硬失败**，绝不会悄悄产出半汉化构建；这也意味着必须使用与翻译清单匹配的官方版本——所以工作流的触发器是 zed-i18n 的 release（它本身就代表"官方版本 + 翻译已就绪"），每天检查两次，官方发版后通常 1 天内跟进，远快于依赖人工 merge 的源码 fork。

语言下拉框包含三项：**跟随系统**（默认行为，按操作系统语言）、**English (United States)**、**简体中文**。两个平台都会在首次启动、还没有配置文件时预置 `ui_locale: "zh-CN"`，所以新安装默认是中文；如果之前已有配置（老用户升级，或 macOS 上从官方版迁移过来），配置里没有这个键就会退回"跟随系统"（英文系统即英文界面），可在设置中改回中文。

注意：翻译由 zed-i18n 项目用 AI 生成并持续迭代，可能存在少量误译，发现问题请到该项目提 issue。

### 首次启动预置配置与便携化补丁（`scripts/apply_portable_patch.py`）

两个平台都靠这个脚本预置首次启动配置——Windows 用 `seed/settings-official.json`（默认简体中文、开启应用内更新、关闭遥测），macOS 用 `seed/settings-official-macos.json`（默认简体中文、开启应用内更新、关闭遥测）。它是一个**基于锚点的纯插入式补丁**（不是 unified diff，不怕上游无关改动），往 `crates/zed/src/main.rs` 里插入一小段代码，有两种模式。

**默认模式（Windows，便携化）**。Zed 官方源码目前**不支持**用环境变量重定向数据目录（社区的[便携模式提案](https://github.com/zed-industries/zed/discussions/21103)尚未落地），只提供编程接口 `paths::set_custom_data_dir()`。因此这个模式在 `init_paths()` 之前插入约 30 行：

- `zed.exe` 所在目录可写 → 自动创建 `data\` 并把全部用户数据重定向进去，同时在 `data\config\settings.json` 预写配置；
- 目录不可写 → 什么都不做，Zed 回退到平台默认目录；
- 用户显式传了 `--user-data-dir` 参数 → 补丁不干预。

**`--seed-only` 模式（macOS，不做便携化）**。在 `init_paths()` 之后插入十几行：如果平台默认位置的 `settings.json` 还不存在，就把预置配置写进去（macOS 为 `~/.config/zed/settings.json`）；已经存在则什么都不做。数据目录完全不碰。

预置配置文件：官方源码构建用 `seed/settings-official.json`，含默认 `ui_locale: zh-CN`；zed-ZH_CN fork 构建用 `seed/settings.json`，含 `ui_language: zh-CN`。

补丁对官方源码和 zed-ZH_CN fork 源码通用，幂等，并在上游代码漂移（锚点/API 消失）时让 CI **明确失败**而不是悄悄产出没打补丁的构建。便携化模式已对官方 v1.27.0 与 zed-ZH_CN v1.27.0 实测通过，`--seed-only` 模式对官方 v1.30.2。

### macOS 打包（官方 `script/bundle-mac`）

macOS 版**不打便携化补丁**，就是用 Zed 官方的打包脚本 `script/bundle-mac aarch64-apple-darwin` 出的标准 `Zed.app`，区别只在源码已注入汉化和预置配置补丁。这条流程会：编译 `zed` 与 `cli` → `cargo bundle` 组装 `Zed.app`（图标、`Info.plist`、文件关联、`zed://` 协议）→ 下载内嵌的 git → adhoc 签名（没有 Apple 开发者证书）→ `hdiutil` 生成带许可协议的 `Zed-aarch64.dmg`。

构建前，工作流的 "Patch bundle-mac for CI" 步骤会调用 zed-i18n 自己发版用的补丁函数 `patch_remote_server_build()`（`uv run python`），对 `bundle-mac` 做两处调整：

- **去掉 `remote_server` 编译**：它是 SSH 远程开发的服务端。官方脚本会把它单独再编一遍（特性集不同，共享 crate 几乎要重编），但它并不进 DMG，只作为独立产物供 App 远程连接时下载。保留它会让托管机上的编译时间近乎翻倍，有超时风险；
- **给 git 下载和 `hdiutil` 打包加重试**：这两步在托管机上偶发失败。

之所以直接复用 zed-i18n 的函数、而不是把正则抄进本仓库：补丁与它 `config/project.toml` 锁定的官方 commit 是配套测试过的，i18n tag 能发布就说明补丁一定能应用；上游脚本变动时会硬失败。

两个平台的应用内更新都指向**本仓库**的 Releases，机制来自 zed-i18n 发版所用的 distribution 补丁层：构建时给 `auto_update` crate 打上补丁，并把更新清单地址（`releases/latest/download/manifest.json`）在编译期烘焙进二进制。`distribution.toml` 里应用标识与上游 Zed 完全一致（补丁把"同名替换"当作显式 no-op），只有发布者链接和更新源指向本仓库——所以应用名、Bundle ID、配置路径都不变。附带效果：帮助菜单多一项 `Zed-zhcn` 链接，"关于"窗口显示 `Build: zed-zhcn · vX.Y.Z`。详见下文"应用内更新"。

Windows 与 macOS 共用同一份 manifest：macOS 资产是 DMG，Windows 资产是 `setup-x64.exe`。Windows 更新时，`installer/zed-zhcn.iss` 以 `/update=true` 模式把新 exe 暂存到 `<app>\install\zed.exe`（不碰正在运行的 exe 和 `data\`），并写入 `updates\versions.txt`；Zed 退出后，官方 `auto_update_helper`（`scripts/apply_windows_update_patch.py` 已把它的换壳清单裁剪成本发行版的实际文件）完成替换与清理。更新器会把 `/DIR=<当前 exe 目录>` 传给安装包，所以单文件、ZIP、安装版都是原地更新。

打包完成后有一道冒烟：运行编译出的二进制（`--printenv`）、挂载 DMG 校验签名、Bundle ID 与架构，并确认预置配置和更新清单地址确实编进了二进制（两者都是以字符串字面量原样编译的运行时数据）。语言包是否打进去**没有**在二进制里做硬校验——zed 的工作区给 `rust-embed` 开了 `compression` 特性，语言包在编译期被 DEFLATE 成字节字面量，二进制里没有明文可查；汉化是否生效由前面的语言包生成与注入步骤保证，这两步出错会直接让构建失败。

### 应用内更新

与官方更新器的差别只在更新源：

- 清单由发版作业统一生成（`scripts/make_update_manifest.py`，随 Release 上传为 `manifest.json` 资产），同时包含 macOS 的 DMG 和 Windows 的 setup.exe；更新器按 `platform` / `arch` 选择自己的资产。资产不匹配时更新检查只会报错，**不会回落到官方 zed.dev 下载英文版**；
- **macOS**：下载本仓库的 DMG，替换 `/Applications/Zed.app`，要求该路径可写（用户自装的应用即满足），与官方版相同；
- **Windows**：下载本仓库的 `setup-x64.exe`，以 silent update 模式装回当前 exe 所在目录；新 exe 先暂存在 `install\`，Zed 退出后由 `auto_update_helper` 完成替换，`data\` 不受影响。单文件、ZIP、安装版行为一致；
- `zed-remote-server`（SSH 远程开发服务端，语言无关）仍按版本号从官方服务器下载，与本地的 zed 版本配对；
- 版本比较是纯 semver（zed 版本号 + 固定的 revision 0），本仓库每个官方版本只发一次包，不会重复提示；
- 已有 `settings.json` 不会被改写。`v1.30.2` 之前（以及任何 `auto_update: false` 配置）的 Windows 版本收不到提示：请手动升级到带更新器的版本，并在设置里打开"自动更新"，之后的版本即可应用内更新；macOS 旧构建同理，手动更新一次后即可应用内更新。

### 编译配置

**Windows**

- 长路径 + 开发者模式 + 符号链接（zed 仓库有约 240 个符号链接）、`CARGO_HOME=C:\c` 短路径——来自 Zed 官方 CI；
- `RUSTFLAGS=-C target-feature=+crt-static` 静态链接 CRT（单文件 exe 不依赖 VC 运行库）——来自 [zed-windows-stable](https://github.com/sonercirit/zed-windows-stable) 的已验证配置；
- 优化级别与 LTO 沿用官方发布同款配置：`cargo --config .cargo/bundle-config.toml`（thin LTO + `codegen-units=1` 等）。相比关闭 LTO 的快速编译配置，exe 体积小 10~25%，编译时间约多半个小时；
- ZIP 用 7-Zip `-mx=9` 制作（压缩率优于 PowerShell 自带的 Compress-Archive，产物仍是标准 .zip）；
- Rust 工具链按源码树里的 `rust-toolchain.toml` 安装，发布渠道写 `stable`，sccache 编译缓存。

**macOS**

- runner 用 `macos-15`（arm64），并用 `DEVELOPER_DIR` 切到镜像自带的 Xcode 26.3：官方 `bundle-mac` 要求 macOS SDK ≥ 26，而镜像默认的 Xcode 是 16.4（`macos-14` runner 已于 2026 年 11 月退役）；
- 直接运行官方 `bash script/bundle-mac aarch64-apple-darwin`，优化配置（`.cargo/bundle-config.toml`）由它自己带上；
- `CARGO_BUILD_JOBS=2`、清理 CoreSimulator 腾磁盘——沿用 zed-i18n 发版工作流的做法；全量编译约 2.5~3 小时；
- 不用 sccache，只缓存 crate 源码：GitHub 每个仓库的 Actions 缓存配额是 10GB，Windows 作业的 sccache 缓存（上限 8G）已占去大半，再加一份 macOS 的会把两边互相挤掉；
- Rust 工具链同样按 `rust-toolchain.toml` 安装，发布渠道写 `stable`；另需 Node 24 跑 `dmg-license` 给 DMG 附上许可协议（官方脚本依赖）；
- 构建时设置 `ZED_I18N_UPDATE_MANIFEST_URL` 等变量，把应用内更新指向本仓库 Releases（机制见"应用内更新"）。

## 跟随官方升级

默认工作流 `Build Windows portable + macOS (zh-CN) · official upstream`（`build-official.yml`）每天 UTC 1:30 / 13:30（北京时间 9:30 / 21:30）自动检查 zed-i18n 是否发布新 release。一次运行分五步：

```
resolve ─┬─> build-windows ─┐
          └─> build-macos ──┴─> release ──> record
```

- **resolve**：解析版本并决定是否构建，输出官方 tag 与 zed-i18n 锁定的 commit，保证两个平台构建的是同一份源码 + 同一份翻译。版本没有变化 → 后面的作业全部跳过，几乎不消耗 Actions 时长；
- **build-windows / build-macos**：并行。各自 checkout 官方源码 → 裁剪语言列表 → 生成中文语言包并注入语言设置；Windows 再打便携补丁后 `cargo build`，macOS 依次打"更新指向本仓库"补丁和预置配置补丁（不做便携化），然后跑官方 `bundle-mac`；
- **release**：两个平台都结束后统一发布到本仓库 Releases（干净 tag 如 `v1.27.0`），Release 说明按实际产出的文件生成。**Windows 产物是发版前提**：macOS 成功则一并发布，失败不影响 Windows 发版；
- **record**：发版成功、且**两个平台的构建都成功**才回写 `latest_build.txt`。macOS 失败时不回写，失败自动重跑看门狗会先自动重试（最多 3 次尝试）；仍未成功则下一次定时检查重新构建，直到该版本的 DMG 补齐；
- 发版作业按实际拿到的产物生成一份 `manifest.json`（最新版本号 + macOS DMG 与 Windows setup.exe 地址）——两个平台的应用内更新都通过它检查与下载（见"应用内更新"）；
- 版本比较是语义化的（`[version]` 比较），zed-i18n 落后于本仓库已发布版本时会正确跳过，不会"降级"覆盖。

### 失败自动重跑

`Auto-retry failed builds`（`auto-retry.yml`）监听默认工作流的完成事件：以 `failure` 结束且总尝试次数 < 3 时，自动处理 macOS arm64 runner 容量不足的问题，避免把 DMG 拖到 12 小时后的下一次定时检查：

- 只认一种失败：macOS 作业**从未拿到 runner 就被取消**（`cancelled`、`steps` 为空、`runner_id` 为 0，日志里是 `The job was not acquired by Runner of type hosted`）。冒烟测试、发版步骤等真实失败**不会**自动重跑——那是确定性问题，重编 2.5 小时也不会变好；
- 处理方式是在一个看门狗 job 内循环：等 5/15 分钟 → 整轮重跑（`cancelled` 作业不在 `rerun failed jobs` 的范围内，只能整轮重跑；已成功的 Windows 会重编一次）→ 轮询到新一轮结束；仍是容量取消就再试，出现真实失败就停；
- 最多 3 次尝试（2 次重跑）；仍未成功就等下一次定时检查兜底（`record` 不通过时 `latest_build.txt` 不会前进）；
- 手动取消整轮 run 的结论是 `cancelled`（不是 `failure`），不会触发自动重跑；
- 用 `GITHUB_TOKEN` 触发的重跑不会再次触发 `workflow_run`，所以重试循环放在同一个 job 里，而不是靠"每次重跑再触发一次看门狗"。

### 兜底工作流

`Build Windows portable (zh-CN) · ZH_CN fallback`（`build.yml`）跟随 [ReachForStar/zed-ZH_CN](https://github.com/ReachForStar/zed-ZH_CN)（zed 源码 fork，rust-i18n 运行时方案，支持 `ui_language` 设置切换语言）构建，**仅手动触发**，发布的 tag 带 `-zhcn` 后缀（如 `v1.27.0-zhcn`）。适用场景：zed-i18n 停止维护、需要 fork 源的运行时语言切换。

### 手动触发

在 Actions 页面选择工作流后点 **Run workflow**：

- **official upstream 工作流**：
  - **force_build**：官方版本没变也强制重新构建（比如改了补丁或工作流之后）。它会**同时重建 Windows 和 macOS**，并把新产物上传到已存在的同名 release（同名文件被覆盖）。给已有 release 补 macOS 包也靠它——比如 `v1.30.2` 发布时还没有 macOS 作业，勾上 `force_build` 手动跑一次即可；
  - **i18n_tag**：指定 zed-i18n 的 ref（如 `v1.27.0-i18n.1`）测试，这种构建不回写 `latest_build.txt`。
- **ZH_CN fallback 工作流**：
  - **source_ref**：指定 zed-ZH_CN 的 tag/分支/commit；留空用其最新 release。该工作流不做版本比较，触发即构建。

## 迁移说明（v1.27.0）

现有 `v1.27.0` release 由旧管线（zed-ZH_CN fork）产出。新管线首次自动发布将发生在官方 v1.28.0 stable + zed-i18n `v1.28.0-i18n.N` 就绪后（版本比较会跳过 ≤1.27.0，不会降级覆盖）。若想提前用新管线重建 v1.27.0：删除旧 release 与 tag 后，手动触发 official 工作流并指定 `i18n_tag: v1.27.0-i18n.1`。

新管线的语言设置键是 `ui_locale`（universal 模式），旧管线的 `ui_language` 会被官方 Zed 忽略（留着无害）。从旧版升级且设置里没有 `ui_locale` 时，界面会跟随系统语言（英文 Windows 即英文），在设置中改为"简体中文"即可。

## 维护指南

日常零维护。唯一可能需要动手的场景：

**官方工作流汉化失败**：说明 zed-i18n 的翻译清单与 checkout 的官方源码不匹配（通常是 zed-i18n 自身 tag 间不同步）。处理：查看 "Generate runtime locale bundles" / "Apply universal localization" 步骤日志，等其修复或换一个 `i18n_tag` 重试。

**语言裁剪失败**：zed-i18n 改了 `config/locales.toml` 的格式导致 `scripts/limit_i18n_locales.py` 找不到 `[[locale]]` / `enabled` 字段。CI 会在 "Restrict bundled locales" 一步明确报错；按新格式调整脚本的解析逻辑后提交，再手动 force_build。

**zed-i18n 停止维护**：两个选择——(a) 手动跑 ZH_CN fallback 工作流出包（如果 zed-ZH_CN 还在维护）；(b) 接管翻译：clone zed-i18n，按其文档跑 extract/翻译流程更新 `manifest` 与 `translations/zh-CN.json`，推到自己的 fork，然后把 `build-official.yml` 里的 `I18N_REPO` 指向它。

**补丁失败**：上游重构了 `main.rs` 导致锚点或 `paths` API 消失，CI 会在 Windows 的 "Apply portable-data-dir patch" 或 macOS 的 "Apply first-run settings patch (non-portable)" 一步明确报错。处理方式：参考报错信息，更新 `scripts/apply_portable_patch.py`——便携化模式看 `ANCHORS` / `RUST_BLOCK`，macOS 用的 `--seed-only` 模式看 `SEED_ONLY_ANCHOR` / `SEED_ONLY_BLOCK`——本地用真实源码验证后提交，再手动 force_build。

**安装包构建失败**：runner 镜像变动导致找不到 `ISCC.exe`，或 Inno Setup 版本升级后 `installer/zed-zhcn.iss` 语法不兼容，CI 会在 "Build setup installer" 一步报错。处理方式：调整 `installer/build-installer.ps1` 里的 ISCC 搜索路径，或按报错修改 `.iss`；不影响 exe / ZIP 产物（它们在前面的步骤已经生成）。

**Windows 自动更新补丁失败**："Patch Windows auto-update plumbing" 报 `expected ... not found`：上游改了 `auto_update_helper` 的换壳清单或 `install_release_windows`。对照报错更新 `scripts/apply_windows_update_patch.py` 的锚点；helper 的 JOBS 必须与本发行版实际安装的文件一致（当前只有根目录的 `zed.exe` + `install\zed.exe`）。

**Windows 安装包 update 模式测试失败**："Test installer update mode" 会检查 `install\zed.exe`、`tools\auto_update_helper.exe`、`updates\versions.txt`，确认正在运行的 exe 和 `data\` 没被动过，并实际运行 helper 完成换壳。先看安装日志和 `tools\auto_update_helper.log`；这一步失败会阻止发版，避免把坏掉的更新器发出去。

**macOS 构建失败**：先看日志停在哪一步。macOS 失败不影响 Windows 发版，修好后等下一次定时自动重试，或手动 `force_build`。

- "Check macOS toolchain" 报 `DEVELOPER_DIR` 不存在：runner 镜像里的 Xcode 版本变了。到 [actions/runner-images](https://github.com/actions/runner-images) 查 `macos-15` 当前自带的 Xcode 26+ 路径，更新 `build-macos` 作业的 `DEVELOPER_DIR`；
- "Patch bundle-mac for CI" 报 `ImportError` / `ValueError`：zed-i18n 改了 `patch_remote_server_build` 的名字或签名，或者官方 `bundle-mac` 结构变了。对照它最新的 `tools/zed_i18n/ci_release.py` 调整那一处调用；
- "Build and bundle Zed" 超时：正常约 2.5~3 小时。确认没有多编东西（比如补丁没生效、又编了一遍 `remote_server`），再考虑把 `timeout-minutes` 往上调（GitHub 托管机上限 360）；
- "Smoke test" 失败：DMG 在冒烟之前就已作为构建产物上传（保留 7 天），先取回来排查：`gh run download <run-id> -n dist-macos`。`--printenv` 超时或非零退出说明二进制起不来；`codesign` 校验失败说明打包或签名出了问题；Bundle ID/架构不对说明 `bundle-mac` 的行为变了；"没有找到预置配置 / 更新清单地址的字符串字面量"说明预置补丁或 `ZED_I18N_UPDATE_MANIFEST_URL` 没生效。日志末尾的几行"locale bundle diagnostics"（路径键出现次数、源文件 SHA-256 摘要是否在二进制里）只供参考，不影响构建结果。

**"Point auto-update at this repo's releases" 失败**：说明 zed-i18n 的 distribution 补丁与当前源码对不上（`_replace_required` 找不到目标文本）。通常是 zed-i18n 自身 tag 间不同步，或上游重构了被补丁的文件；对照报错里的目标文本和它最新的 `tools/zed_i18n/distribution.py` 排查。

## 本地构建

不必本地构建，CI 全自动。若想自己编译（以官方源码管线为例）：

```powershell
# 本仓库路径(按需修改)
$Portable = 'D:\path\to\zed-zhcn-portable'

git clone https://github.com/LI-NA/zed-i18n zed-i18n
git -C zed-i18n checkout v1.27.0-i18n.1            # 或最新 vX.Y.Z-i18n.N
# 检出官方源码到 zed-i18n 期望的位置(版本与 commit 以其 config/project.toml 为准)
git clone --branch v1.27.0 https://github.com/zed-industries/zed zed-i18n\.cache\zed\v1.27.0

cd zed-i18n
# 只打包中文 + 英文
python "$Portable\scripts\limit_i18n_locales.py" config\locales.toml --keep en-US,zh-CN
uv run zed-i18n generate-runtime-bundles --zed-root .cache\zed\v1.27.0
uv run zed-i18n apply-universal --zed-root .cache\zed\v1.27.0
# 应用内更新指向本仓库 Releases(CI 同款;必须在 apply-universal 之后)
uv run python "$Portable\scripts\apply_distribution_patches.py" `
  --zed-root ".cache\zed\v1.27.0" --config "$Portable\distribution.toml"
# 按本发行版裁剪 helper 换壳清单,并让更新器把 /DIR 传给安装包
python "$Portable\scripts\apply_windows_update_patch.py" ".cache\zed\v1.27.0"
cd .cache\zed\v1.27.0
python "$Portable\scripts\apply_portable_patch.py" . --seed-settings "$Portable\seed\settings-official.json"
Set-Content crates\zed\RELEASE_CHANNEL 'stable' -NoNewline
$env:RUSTFLAGS = '-C target-feature=+crt-static'
$env:ZED_I18N_UPDATE_MANIFEST_URL = 'https://github.com/Kitsune2077/zed-zhcn-portable/releases/latest/download/manifest.json'
$env:ZED_I18N_RELEASE_TAG = 'v1.27.0'
$env:ZED_I18N_REVISION = '0'
cargo --config .cargo\bundle-config.toml build --release -p zed -p auto_update_helper
# 产物:target\release\zed.exe、target\release\auto-update-helper.exe

# 可选:打 setup 安装包(需要 Inno Setup 6,ISCC.exe 在 PATH 或默认安装目录)
powershell -File "$Portable\installer\build-installer.ps1" `
  -ZedRoot . -Version 1.27.0 `
  -SeedSettings "$Portable\seed\settings-official.json" `
  -AutoUpdateHelper ".\target\release\auto-update-helper.exe" `
  -DistDir "$Portable\dist"
```

要求：Windows 10+、VS 2022 C++ 构建工具、启用开发者模式和长路径、Rust（经 rustup）、[uv](https://docs.astral.sh/uv/)、Python 3.12+。全量编译约 1~3 小时（取决于 CPU），磁盘需要 30GB+。

macOS（Apple Silicon）同理，只是最后一步换成官方打包脚本：

```zsh
# 本仓库路径(按需修改)
Portable=/path/to/zed-zhcn-portable

git clone https://github.com/LI-NA/zed-i18n zed-i18n
git -C zed-i18n checkout v1.30.2-i18n.1               # 或最新 vX.Y.Z-i18n.N
git clone --branch v1.30.2 https://github.com/zed-industries/zed zed-i18n/.cache/zed/v1.30.2

cd zed-i18n
# 只打包中文 + 英文(脚本需要 Python 3.10+,借 uv 的环境跑最省事)
uv run python "$Portable/scripts/limit_i18n_locales.py" config/locales.toml --keep en-US,zh-CN
uv run zed-i18n generate-runtime-bundles --zed-root .cache/zed/v1.30.2
uv run zed-i18n apply-universal --zed-root .cache/zed/v1.30.2
# 应用内更新指向本仓库 Releases(CI 同款)
uv run python "$Portable/scripts/apply_distribution_patches.py" --zed-root .cache/zed/v1.30.2 --config "$Portable/distribution.toml"
# 预置配置(默认中文 / 开启应用内更新 / 关闭遥测),不做便携化
uv run python "$Portable/scripts/apply_portable_patch.py" .cache/zed/v1.30.2 --seed-settings "$Portable/seed/settings-official-macos.json" --seed-only
# 可选:去掉 remote_server 编译(CI 同款;本机不怕慢可以跳过)
uv run python -c "from pathlib import Path; from tools.zed_i18n.ci_release import patch_remote_server_build; patch_remote_server_build(Path('.cache/zed/v1.30.2').resolve(), 'macos')"

cd .cache/zed/v1.30.2
printf 'stable' > crates/zed/RELEASE_CHANNEL
# 默认 Xcode 的 SDK 低于 26 时需先切换,例如:
#   export DEVELOPER_DIR=/Applications/Xcode_26.3.app/Contents/Developer
# 这三个变量把更新器指向本仓库的清单(缺第一个则更新器不启用)
ZED_I18N_UPDATE_MANIFEST_URL='https://github.com/Kitsune2077/zed-zhcn-portable/releases/latest/download/manifest.json' \
ZED_I18N_RELEASE_TAG=v1.30.2 \
ZED_I18N_REVISION=0 \
  ./script/bundle-mac aarch64-apple-darwin
# 产物:target/aarch64-apple-darwin/release/Zed-aarch64.dmg
```

要求：Apple Silicon、Xcode 或 Command Line Tools 26+（官方 `bundle-mac` 要求 macOS SDK ≥ 26）、Rust（经 rustup）、uv、Python 3.12+、Node.js（给 DMG 附许可协议用）。编译时间取决于机器，在 GitHub 托管机上实测约 2.5~3 小时；磁盘需要留出几十 GB。

## 已知限制

- **两个平台的应用内更新都只认本仓库的 Releases**：更新检查失败（如网络不通）只会报错，不会回落到官方英文版；远程开发所需的 `zed-remote-server` 仍按版本号从官方服务器下载（语言无关，与本地版本配对）。macOS 要求 `/Applications/Zed.app` 可写；Windows 要求 exe 所在目录可写（单文件/ZIP/安装版都是原地更新），只读目录会导致更新失败。
- **Windows 更新时 exe 会在退出后替换**：更新包先把新 exe 放进 `install\`，Zed 退出后由 helper 完成替换并清理；如果 helper 因权限/杀毒软件失败，下次启动仍是旧版本，可重新检查更新或手动覆盖。
- **语言选项固定为三项**：跟随系统 / English / 简体中文，内置语言包只有中文和英文两种。ZH_CN fallback 构建是中文单语（只能通过 `ui_language` 在中文/英文间切换，无设置界面选项）。
- **翻译为 AI 生成**（zed-i18n 项目），可能存在误译；zed-ZH_CN fork 构建为社区维护的翻译。
- **产物均未签名**：Windows exe 会触发 SmartScreen；macOS app 只有 adhoc 签名，首次打开需右键"打开"或解除隔离属性，通用链接（universal links）等依赖签名的特性不可用。介意者可自行签名。
- 官方 Windows 安装包额外带的 `conpty.dll`/`OpenConsole.exe` 等伴生文件未包含（参考项目 zed-windows-stable 长期单文件分发未报告集成终端问题）；若你遇到终端异常，请提 issue，可在 ZIP 版中补上这些 DLL。
- **预置配置只对全新安装生效**：两个平台都只在"还没有配置文件"时预置默认中文、开启应用内更新和关闭遥测。已有配置（老用户升级，或从官方版迁移过来）不会被改写，界面语言、遥测和 `auto_update` 沿用现有设置；需要的话在设置里手动调整。
- macOS 只提供 Apple Silicon（arm64）版本，没有 Intel 版。

## 致谢

- [Zed Industries](https://github.com/zed-industries/zed) —— Zed 编辑器本体（GPL-3.0）
- [LI-NA/zed-i18n](https://github.com/LI-NA/zed-i18n) —— 官方源码汉化工具集与简体中文翻译（默认管线）
- [ReachForStar/zed-ZH_CN](https://github.com/ReachForStar/zed-ZH_CN) —— 简体中文汉化（fallback 管线）
- [sonercirit/zed-windows-stable](https://github.com/sonercirit/zed-windows-stable) —— Windows 单文件构建的编译配置参考

## 许可

- 本仓库的构建脚本与补丁：[GPL-3.0](LICENSE)
- 构建产物：Zed 源码为 GPL-3.0（部分组件 Apache-2.0），翻译内容源自 zed-i18n（GPL-3.0），按原协议分发
- "Zed" 名称与商标归 Zed Industries 所有，本构建为非官方社区版本
