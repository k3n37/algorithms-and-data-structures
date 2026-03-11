from algorithms.top_k import top_k


def test_top_k_returns_highest_values() -> None:
    assert top_k([9, 1, 5, 3, 8, 11], 3) == [11, 9, 8]


def test_top_k_handles_zero_or_negative_k() -> None:
    assert top_k([9, 1, 5], 0) == []
