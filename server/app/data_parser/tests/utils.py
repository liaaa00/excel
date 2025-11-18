from typing import TypedDict, Callable, TypeVar, Generic
from app.data_parser.types import PaginationConfig

C = TypeVar('C', bound=dict)
D = TypeVar('D')


class TestCase(TypedDict, Generic[C, D]):
    description: str
    config: PaginationConfig[C]
    judge: list[tuple[Callable[[D], bool], str]]
