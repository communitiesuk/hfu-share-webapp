from collections.abc import Sequence


def _get_bucket(
    value: int | float,
    rules: Sequence[tuple[int | float, str]],
    default: str,
) -> str:
    for threshold, label in rules:
        if value < threshold:
            return label

    return default


TOKEN_COUNT_BUCKETS = [
    (1, "0"),
    (2, "1"),
    (3, "2"),
    (4, "3"),
]

PAGE_NUMBER_BUCKETS = [
    (2, "1"),
    (6, "2-5"),
    (11, "6-10"),
]

DURATION_SECOND_BUCKETS = [
    (5, "0-5s"),
    (10, "5-10s"),
    (30, "10-30s"),
    (60, "30-60s"),
]

ROW_COUNT_BUCKETS = [
    (100, "0-100"),
    (1_000, "100-1k"),
    (10_000, "1k-10k"),
    (100_000, "10k-100k"),
]

_MB = 1024 * 1024
FILE_SIZE_BUCKETS = [
    (_MB, "0-1MB"),
    (10 * _MB, "1-10MB"),
    (50 * _MB, "10-50MB"),
    (100 * _MB, "50-100MB"),
    (250 * _MB, "100-250MB"),
    (500 * _MB, "250-500MB"),
]


def get_token_count_bucket(count: int) -> str:
    return _get_bucket(count, TOKEN_COUNT_BUCKETS, "4+")


def get_page_number_bucket(page_number: int) -> str:
    return _get_bucket(page_number, PAGE_NUMBER_BUCKETS, "11+")


def get_duration_bucket(seconds: float) -> str:
    return _get_bucket(seconds, DURATION_SECOND_BUCKETS, "60s+")


def get_row_count_bucket(count: int) -> str:
    return _get_bucket(count, ROW_COUNT_BUCKETS, "100k+")


def get_file_size_bucket(size: int) -> str:
    return _get_bucket(size, FILE_SIZE_BUCKETS, "500MB+")
