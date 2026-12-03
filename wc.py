def top_words(path):
    with open(path, "r", encoding="utf-8") as f:
        counts = {}
        for w in f.read().lower().split():
            if len(w) >= 3:
                counts[w] = counts.get(w, 0) + 1
    return counts


print(top_words("d1_wordcount/input.txt"))