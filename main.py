from faster_whisper import WhisperModel
import yt_dlp
import uuid
import os

video_url = "https://www.youtube.com/watch?v=uwH8eCXkFd0"

filename = f"{uuid.uuid4()}.m4a"

# Model AI
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

# Download audio YouTube
ydl_opts = {
    "format": "m4a/bestaudio/best",
    "outtmpl": filename,
    "quiet": False
}

print("Sedang mengunduh audio...")

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([video_url])

print("Sedang memproses audio ke teks...")

# Speech-to-text
segments, info = model.transcribe(
    filename,
    language="id"
)

# Gabungkan semua teks
text = " ".join(segment.text for segment in segments)

print("\nHasil Teks:\n")
print(text)

# Simpan ke file
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)

# Hapus audio sementara
if os.path.exists(filename):
    os.remove(filename)

print("\nSelesai. Hasil disimpan ke output.txt")