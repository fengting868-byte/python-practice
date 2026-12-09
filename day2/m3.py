from wc_lib import top_words

try:
    result = top_words(r"D:\dev\practice\d1_wordcount\input.txt", 3)
    print(result)
except FileNotFoundError:
    print("找不到文件，请检查路径。")
except Exception as e:
    print(f"出错了：{e}")