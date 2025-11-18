from typing import Callable, TypeVar, Optional, Union

R = TypeVar('R')


def retry(
    func: Callable[..., R],
    max_retries: int = 3,
    on_error: Optional[Callable[[Exception], None]] = None,
) -> Callable[..., R]:
    """Retry a function when it fails.

    Args:
        func (Callable[[T],R]): Function to retry
        max_retries (int, optional): Max retry time. Defaults to 3.

    Returns:
        Callable[[T],R]: Wrapper function
    """

    def wrapper(*args, **kwargs) -> R:
        retries = 0
        while retries < max_retries:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                retries += 1
                if retries == max_retries:
                    if on_error:
                        on_error(e)
                    raise e

    return wrapper
