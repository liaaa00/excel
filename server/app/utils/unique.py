from typing import TypeVar

T = TypeVar('T')


def unique(li: list[T]):
    """Unique list

    Args:
        li (list): Origin list to unique

    Returns:
        list: Unique list
    """
    return list(set(li))
