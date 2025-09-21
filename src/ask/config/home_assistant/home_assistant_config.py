from pydantic import BaseModel
from enum import Enum
from typing import List


class EntityType(str, Enum):
    LIGHT = "light"
    SWITCH = "switch"
    ALARM_CONTROL_PANEL = "alarm_control_panel"

class HAEntity(BaseModel):
    entity_id: str
    entity_type: EntityType

class HomeAssistantConfig(BaseModel):
    url: str
    token_file: str
    entities: List[HAEntity]
