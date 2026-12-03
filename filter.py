with open("d1_wordcount/input.txt", "r", encoding="utf-8") as f:
    counts = {}
    for w in f.read().lower().split():
        if len(w) >= 3:
            counts[w] = counts.get(w, 0) + 1

print(counts)