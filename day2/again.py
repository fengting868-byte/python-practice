import string


def top_words(path, n=10):
    with open(path, "r", encoding="utf-8") as f:
        counts = {}
        for w in f.read().lower().split():
            w = w.strip(string.punctuation)
            if len(w) >= 3:
                counts[w] = counts.get(w, 0) + 1

    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:n]


print(top_words(r"D:\dev\practice\d1_wordcount\input.txt"))