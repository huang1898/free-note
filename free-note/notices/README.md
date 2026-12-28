# free-note 随附插件和工具

以下版本对应本机 Notepad++ 8.9.6.4 x64 安装目录中的组件。这里记录了 DLL、EXE 的版本信息及上游项目的授权声明。插件名称、作者和发行标签可与 [Notepad++ 的 x64 插件清单](https://github.com/notepad-plus-plus/nppPluginList/blob/v1.9.6/src/pl.x64.json)核对。各组件保留自己的名称和许可。

| 组件和版本 | 作者或版权信息 | 许可和随附文件 |
| --- | --- | --- |
| [MIME Tools 3.1](https://github.com/npp-plugins/mimetools/tree/v3.1) | Don HO | GPL v3，见 [mimeTools-license.txt](mimeTools-license.txt) |
| [NppConverter 4.7](https://github.com/npp-plugins/converter/tree/v4.7) | Don HO | GPL v3，见 [NppConverter-license.txt](NppConverter-license.txt) |
| [NppExport 0.4.0](https://github.com/chcg/NPP_ExportPlugin/tree/0.4.0) | DLL 标注 Copyright (C) 2022 | 此版本的源码仓库没有独立许可文件，详见下方说明 |
| [JsonTools 8.5](https://github.com/molsonkiko/JsonToolsNppPlugin/tree/v8.5) | Mark Johnston Olson，DLL 标注 Copyright © molsonkiko 2022–2026 | Apache 2.0，见 [JsonTools-license.txt](JsonTools-license.txt) |
| [JSON Viewer 2.1.1.0](https://github.com/NPP-JSONViewer/JSON-Viewer/tree/v2.1.1.0) | Kapil Ratnani、Rajendra Singh | MIT，见 [NPPJSONViewer-license.txt](NPPJSONViewer-license.txt) |
| [nppPluginList 1.96](https://github.com/notepad-plus-plus/nppPluginList/tree/v1.9.6) | Don HO，Notepad++ Community | GPL v2 或更高版本，另见 [nppPluginList-notice.txt](nppPluginList-notice.txt) 中的原始声明及说明 |
| [WinGUp 5.41](https://github.com/notepad-plus-plus/wingup/tree/v5.4.1) | Don HO | LGPL v3，见程序目录中的 `updater/LICENSE`、[curl 声明](WinGUp-curl-COPYING.txt)和 [TinyXML 声明](WinGUp-TinyXML-notice.txt) |

NppExport 的 [0.4.0 版说明](https://github.com/chcg/NPP_ExportPlugin/blob/0.4.0/README.md)指向 [SourceForge 项目](https://sourceforge.net/projects/npp-plugins/files/NppExport/)。目前无法从这一版源码确认独立的再分发条款。对外发布前，请核实授权或从发布包中移除该组件。

插件清单的版本字符串 1.96 对应 [v1.9.6 版资源定义](https://github.com/notepad-plus-plus/nppPluginList/blob/v1.9.6/src/resource.h)，WinGUp 的 5.41 对应 [v5.4.1 版资源定义](https://github.com/notepad-plus-plus/wingup/blob/v5.4.1/src/resource.h)。插件清单的声明取自 [nppPluginList.rc](https://github.com/notepad-plus-plus/nppPluginList/blob/v1.9.6/src/nppPluginList.rc) 文件头。完整的 GNU GPL v3 文本见程序目录下的 `LICENSE`。
