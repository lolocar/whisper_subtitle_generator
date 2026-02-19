# Whisper Subtitle Generator

一個使用Whisper語音識別模型自動為視頻文件生成字幕的Python程序。

## 🔧 功能特點

- 使用OpenAI的Whisper模型進行高準確度語音識別
- 自動從視頻文件中提取音頻
- 生成標準SRT格式字幕文件
- 支援多語言識別
- 自動時間戳處理

## 📦 安裝要求

```bash
pip install -r requirements.txt
```

## 🚀 使用方法

```bash
python whisper_subtitle_generator.py
```

## 📝 用法說明

1. 將您的視頻文件命名為 `input_video.mp4`
2. 執行腳本
3. 程序會自動生成 `output_subtitles.srt` 字幕文件

## 📁 文件結構

```
whisper_subtitle_generator/
├── whisper_subtitle_generator.py    # 主程序
├── README.md                       # 這個文件
└── requirements.txt                # 依賴包列表
```

## ⚙️ 配置選項

您可以通過修改腳本中的參數來調整：
- Whisper模型大小 (`tiny`, `base`, `small`, `medium`, `large`)
- 語言設定
- 輸出文件名

## 📋 注意事項

- 第一次運行會下載Whisper模型文件
- 需要安裝FFmpeg用於音頻處理
- 支援的語言包括：中文、英文、法文、德文、西班牙文等100多種語言

## 🤝 貢獻

歡迎提交問題和改進建議！

## 🔒 授權

MIT License