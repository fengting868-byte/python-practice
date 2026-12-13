import string

def top_words(path, n=10, min_len=3, words_only=False):
    with open(path, "r", encoding="utf-8") as f:
        counts = {}
        for w in f.read().lower().split():
            w = w.strip(string.punctuation)
            if len(w) >= min_len:
                counts[w] = counts.get(w, 0) + 1

    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    top = ranked[:n]

    if words_only:
        return [w for w, c in top]
    return top
print(top_words(r"D:\dev\practice\d1_wordcount\input.txt", 3))