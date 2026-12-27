from collections import defaultdict

def invert_dict(d: dict) -> dict:
    res = defaultdict(list)
    for k, v in d.items():
        res[str(v)].append(k)
    return {
        k: sorted(v)
        for k, v in res.items()
    }
