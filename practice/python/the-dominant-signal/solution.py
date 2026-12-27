from collections import Counter

def most_frequent(items: list) -> list:
    freq = Counter(items)
    if not freq:
        return []
    mx = max(freq.values())
    return sorted([
        val
        for val, fq in freq.items()
        if fq == mx
    ])
