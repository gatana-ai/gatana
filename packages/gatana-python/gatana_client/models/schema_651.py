from enum import Enum


class Schema651(str, Enum):
    NODE24 = "node24"
    PYTHON313 = "python313"

    def __str__(self) -> str:
        return str(self.value)
