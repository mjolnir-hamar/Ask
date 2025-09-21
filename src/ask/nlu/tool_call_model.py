from pydantic import BaseModel, Field
from typing import Dict, Any


class ToolCall(BaseModel):
    name: str
    arguments: Dict[str, Any]
    return_value: Any | None = Field(None)
