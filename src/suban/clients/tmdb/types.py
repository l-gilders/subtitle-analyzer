
from typing import Annotated, TypeVar
from pydantic import field_validator, Field

Year = Annotated[int, Field(ge=1000, le=9999)]
Page = Annotated[int, Field(ge=1)]
NonNegativeInt = Annotated[int, Field(ge=0)]
Score = Annotated[float, Field(ge=0)]