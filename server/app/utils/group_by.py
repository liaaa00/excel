from typing import Sequence, Callable, DefaultDict, TypeVar
from collections import defaultdict

T = TypeVar('T')
R = TypeVar('R')


def group_by(
    iterable: Sequence[T], key: Callable[[T], R]
) -> DefaultDict[R, list[T]]:
    """Group by key"""
    res: DefaultDict[R, list[T]] = defaultdict(list)
    for item in iterable:
        k = key(item)
        res[k].append(item)
    return res
