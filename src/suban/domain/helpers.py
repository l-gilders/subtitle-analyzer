
from typing import Protocol, runtime_checkable

@runtime_checkable
class Stringifiable(Protocol):
    def __str__(self) -> str: ...

class URL:
    def __init__(self, path = ""):
        self._path = path
        
    def resolve(self):
        return self._path

    def __str__(self) -> str:
        return self.resolve()

    def __truediv__(self, other: Stringifiable):
        s = str(other).removeprefix('/').removesuffix('/')
        return URL(self._path + '/' + s)