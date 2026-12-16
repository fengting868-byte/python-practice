import os

EXT_TO_CAT = {
    ".jpg": "图片", ".jpeg": "图片", ".png": "图片", ".gif": "图片",
    ".bmp": "图片", ".webp": "图片", ".svg": "图片",
    ".pdf": "文档", ".doc": "文档", ".docx": "文档", ".txt": "文档",
    ".md": "文档", ".ppt": "文档", ".pptx": "文档", ".xls": "文档", ".xlsx": "文档",
    ".mp3": "音频", ".wav": "音频", ".flac": "音频", ".m4a": "音频",
    ".mp4": "视频", ".mkv": "视频", ".avi": "视频", ".mov": "视频",
    ".zip": "压缩包", ".rar": "压缩包", ".7z": "压缩包", ".tar": "压缩包", ".gz": "压缩包",
    ".py": "代码", ".js": "代码", ".ts": "代码", ".java": "代码", ".c": "代码",
    ".cpp": "代码", ".h": "代码", ".html": "代码", ".css": "代码",
    ".json": "代码", ".sql": "代码",
}
def classify(filename):
    ext = os.path.splitext(filename)[1].lower()
    return EXT_TO_CAT.get(ext, "其他")

print(classify("photo.JPG"))
print(classify("report.final.pdf"))
print(classify("README"))
print(classify(".gitignore"))
print(classify("song.MP3"))
print(classify("archive.tar.gz"))