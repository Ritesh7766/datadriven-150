def dedup_preserve_order(items: list) -> list:
    visited = set()
    res = []
    for i in items:
        if i not in visited:
            res.append(i)
            visited.add(i)
    return res
