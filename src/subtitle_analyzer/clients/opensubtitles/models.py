
from dataclasses import dataclass

from ..shared.models import Base

@dataclass
class FileInfo(Base):  
    file_id: int
    cd_number: int
    file_name: int