from enum import Enum


class TransportConfigType(str, Enum):
    EMAIL = "email"
    HOSTED = "hosted"
    HTTPSTREAMING = "httpstreaming"
    LOCAL = "local"
    OPENAPI = "openapi"
    SELF = "self"
    SSE = "sse"
    STDIO = "stdio"

    def __str__(self) -> str:
        return str(self.value)
