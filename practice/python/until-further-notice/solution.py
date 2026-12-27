def forward_fill(values: list) -> list:
    if not values:
        return []
    prev = values[0]
    for i in range(1, len(values)):
        if values[i] is None:
            values[i] = prev
        else:
            prev = values[i]
    return values
