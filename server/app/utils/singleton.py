import functools
from typing import TypeVar

T = TypeVar('T')


def singleton(cls: T):
    """Singleton decorator"""
    instances = {}

    @functools.wraps(cls)
    def wrapper(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return wrapper
