from solution import chunk_text
with open(r"D:\dev\practice\d1_wordcount\input.txt", encoding="utf-8") as f:
    text = f.read()

print(text)
chunks = chunk_text(text, 50, 10)
print(f"一共切成 {len(chunks)} 块")