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
            result = []
            for w, c in top:
                result.append(w)
            return result

    return top

print(top_words(r"D:\dev\practice\d1_wordcount\input.txt", words_only=True))
if __name__ == "__main__":
    result = top_words(r"D:\dev\practice\d1_wordcount\input.txt")
    assert isinstance(result, list)
    assert result[0] == ("fox", 5)
    assert len(result) == 10
    print("全部通过 ✅")