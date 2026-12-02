with open("input.txt","r",encoding="utf-8") as f:
    counts = {}
    for w in f.read().lower().split():
        counts[w] = counts.get(w,0) + 1

print(counts)