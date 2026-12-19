
from dataclasses import dataclass
from abc import ABC

class Base(ABC):
    @classmethod
    def from_dict(cls, data: dict[str, any]):
        valid_fields = cls.__dataclass_fields__.keys()
        return cls(**{k: v for k, v in data.items() if k in valid_fields})