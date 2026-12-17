def top_words(text: str, stopwords: set[str], top_n: int = 5) -> list[tuple[str, int]]:
    word_count: dict[str, int] = {}
    text = text.lower()
    for pun in (',','!','?',';',':', '.'):
        text = text.replace(pun, " ")

    text_lst = [w for w in text.split() if w not in stopwords]

    for word in text_lst:
        word_count[word] = word_count.get(word, 0)+1
    sorted_wc = sorted(word_count.items(), key=lambda item: item[1], reverse=True)
    return sorted_wc[:top_n]


sample_text = """
Python is great for AI engineering, and Python is clean to read.
AI systems rely on data, clean code, and fast iteration!
Good data beats complex models when data is clean.
"""
stopwords = {"is", "for", "and", "to", "on", "when", "a", "the"}

lst = top_words(sample_text, stopwords)

print("===Top 5 words ===")
for elm in lst:
    print(f'{elm[0]}: {elm[1]}')
