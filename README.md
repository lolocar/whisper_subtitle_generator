# Whisper Subtitle Generator

一个使用 Whisper 语音识别模型自动为视频文件生成字幕的 Python 程序，提供桌面 GUI 和命令行两种使用方式。

## 🔧 功能特点

- 使用 OpenAI 的 Whisper 模型进行高准确度语音识别
- 自动从视频文件中提取音频
- 生成标准 SRT 格式字幕文件
- 支援 100 多种语言识别
- 自动时间戳处理
- PyQt6 桌面图形界面（拖放支持、进度显示）

## 📦 安装要求

```bash
pip install -r requirements.txt
```

**注意：**
- 首次运行会下载 Whisper 模型文件
- 需要安装 FFmpeg 用于音频处理（Linux: `sudo apt install ffmpeg`，macOS: `brew install ffmpeg`）

## 🚀 使用方法

### 图形界面（推荐）

```bash
python gui_app.py
```

启动桌面应用程序：
1. 拖放视频文件到指定区域，或点击"选择视频文件"按钮
2. 选择模型大小（`tiny`/`base`/`small`/`medium`/`large`）
3. 选择目标语言
4. 设置输出路径
5. 点击"开始生成字幕"

### 命令行

```bash
python whisper_subtitle_generator.py
```

1. 将您的视频文件命名为 `input_video.mp4`
2. 执行脚本
3. 程序会自动生成 `output_subtitles.srt` 字幕文件

## 📁 文件结构

```
whisper_subtitle_generator/
├── whisper_subtitle_generator.py    # 核心字幕生成引擎
├── gui_app.py                       # PyQt6 桌面应用
├── README.md                        # 这个文件
└── requirements.txt                 # 依赖包列表
```

## ⚙️ 配置选项

您可以修改以下参数：
- **模型大小**: `tiny`（最快，最低精度）→ `large`（最慢，最高精度）
- **语言设定**: 支援中文、英文、法文、德文、西班牙文等 100 多种语言
- **输出文件名**: 自定义输出路径

## 📋 注意事项

- 第一次运行会下载 Whisper 模型文件（根据模型大小 75MB - 1.5GB）
- 需要安装 FFmpeg 用于音频处理
- GUI 应用会自动保存用户设置（模型、语言、输出目录）
- 支援的视频格式：MP4、MKV、AVI、MOV、FLV、WMV、WebM

## 🤝 贡献

欢迎提交问题和改进建议！

## 🔒 授权

MIT License
