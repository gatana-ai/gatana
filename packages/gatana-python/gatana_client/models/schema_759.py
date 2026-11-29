from enum import Enum


class Schema759(str, Enum):
    ALL_TOOLS = "all-tools"
    APP_TOOLS = "app-tools"
    NO_TOOLS = "no-tools"

    def __str__(self) -> str:
        return str(self.value)
