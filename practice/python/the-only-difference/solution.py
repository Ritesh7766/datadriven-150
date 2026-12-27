def mismatched_words(sentence_a: str, sentence_b: str) -> list[str]:
    s1 = set(sentence_a.split())
    s2 = set(sentence_b.split())

    res1 = [
        w
        for w in sentence_a.split()
        if w not in s2
    ]
    res2 = [
        w
        for w in sentence_b.split()
        if w not in s1
    ]
    return res1 + res2
