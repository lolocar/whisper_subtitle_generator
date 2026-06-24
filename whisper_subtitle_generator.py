import whisper
import subprocess
import os
import tempfile
import shlex
from datetime import timedelta

class WhisperSubtitleGenerator:
    def __init__(self, model="base"):
        """
        初始化Whisper
        model: 可選 'tiny', 'base', 'small', 'medium', 'large'
        """
        self.model = whisper.load_model(model)
    
    def extract_audio_from_video(self, video_path, audio_path):
        """從視頻中提取音頻"""
        try:
            cmd = f'ffmpeg -i {shlex.quote(video_path)} -vn -acodec pcm_s16le -ar 44100 -ac 2 {shlex.quote(audio_path)}'
            subprocess.run(cmd, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"音頻已提取: {audio_path}")
            return True
        except Exception as e:
            print(f"提取音頻失敗: {e}")
            return False
    
    def transcribe_audio(self, audio_path, language="zh", progress_callback=None):
        """使用Whisper進行語音識別"""
        try:
            # 使用Whisper進行轉錄
            if progress_callback:
                progress_callback("正在識別語音...", 30)
            result = self.model.transcribe(audio_path, language=language)
            if progress_callback:
                progress_callback("語音識別完成", 80)
            return result
        except Exception as e:
            print(f"轉錄失敗: {e}")
            return None
    
    def create_srt_format(self, segments):
        """創建SRT格式字幕"""
        srt_content = ""
        
        for i, segment in enumerate(segments, 1):
            start_time = self.format_timestamp(segment['start'])
            end_time = self.format_timestamp(segment['end'])
            text = segment['text'].strip()
            
            srt_content += f"{i}\n"
            srt_content += f"{start_time} --> {end_time}\n"
            srt_content += f"{text}\n\n"
        
        return srt_content
    
    def format_timestamp(self, seconds):
        """格式化時間戳"""
        td = timedelta(seconds=seconds)
        hours = td.seconds // 3600
        minutes = (td.seconds % 3600) // 60
        secs = td.seconds % 60
        millisecs = td.microseconds // 1000

        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millisecs:03d}"
    
    def generate_subtitles(self, video_path, output_srt, language="zh", progress_callback=None):
        """生成字幕文件"""
        # 創建臨時音頻文件
        temp_audio_fd, temp_audio = tempfile.mkstemp(suffix=".wav")
        os.close(temp_audio_fd)

        if progress_callback:
            progress_callback("正在提取音頻...", 5)

        try:
            # 提取音頻
            if not self.extract_audio_from_video(video_path, temp_audio):
                return False

            if progress_callback:
                progress_callback("音頻提取完成", 25)

            print("開始語音識別...")
            # 語音識別
            result = self.transcribe_audio(temp_audio, language, progress_callback)

            if result is None:
                print("語音識別失敗")
                return False

            # 創建SRT格式
            if progress_callback:
                progress_callback("正在生成字幕文件...", 85)
            srt_content = self.create_srt_format(result['segments'])

            # 保存字幕文件
            with open(output_srt, 'w', encoding='utf-8') as f:
                f.write(srt_content)

            if progress_callback:
                progress_callback("字幕文件已生成", 95)

            print(f"字幕文件已生成: {output_srt}")
            return True
        finally:
            # 始終清理臨時文件
            if os.path.exists(temp_audio):
                os.remove(temp_audio)
            if progress_callback:
                progress_callback("清理完成", 100)

# 使用示例
def main():
    # 創建字幕產生器，使用base模型（速度快）
    generator = WhisperSubtitleGenerator(model="base")
    
    # 設置文件路徑
    video_file = "input_video.mp4"  # 輸入視頻
    subtitle_file = "output_subtitles.srt"  # 輸出字幕
    
    # 生成字幕
    print("開始生成字幕...")
    success = generator.generate_subtitles(video_file, subtitle_file, language="zh")
    
    if success:
        print("✅ 字幕生成成功！")
        print(f"字幕文件位置: {subtitle_file}")
    else:
        print("❌ 字幕生成失敗！")

if __name__ == "__main__":
    main()