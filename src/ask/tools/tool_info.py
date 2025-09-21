from pydantic import BaseModel
from typing import List, Dict
from enum import Enum


class ToolType(Enum):
    FUNCTION = "function"

class ToolParameterType(Enum):
    OBJECT = "object"

class ToolParameterPropertyType(Enum):
    STRING = "string"

class ToolParameterProperty(BaseModel):
    type: str
    description: str

class ToolParameters(BaseModel):
    type: str
    properties: Dict[str, ToolParameterProperty]
    required: List

class ToolFunction(BaseModel):
    name: str
    description: str
    parameters: ToolParameters | None = None

class ToolInfo(BaseModel):
    type: str
    function: ToolFunction
