from heapq import heappush, heappushpop


def top_k(values: list[int], k: int) -> list[int]:
    """Return the highest k values in descending order."""
    if k <= 0:
        return []

    heap: list[int] = []
    for value in values:
        if len(heap) < k:
            heappush(heap, value)
        else:
            heappushpop(heap, value)

    return sorted(heap, reverse=True)
