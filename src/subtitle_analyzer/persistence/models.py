
from dataclasses import dataclass
from abc import ABC

@dataclass
class ModelBase(ABC):
    """The base class for persistence models."""

class SubtitleMetaData(ModelBase):
    file_id: int