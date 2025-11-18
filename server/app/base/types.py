from typing import Literal
from enum import Enum

BaseProduct = Literal["FEISHU", "LARK"]


class DiffType(Enum):
    ADD = "ADD"
    DELETE = "DELETE"
    UPDATE = "UPDATE"
