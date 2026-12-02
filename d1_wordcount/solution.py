with open("input.txt","r",encoding="utf-8") as f:
    counts = {}
    for w in f.read().lower().split():
        counts[w] = counts.get(w,0) + 1

print(counts)
top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:10]
for i, (word, count) in enumerate(top, 1):
    print(f"{i}. {word}   {count}")