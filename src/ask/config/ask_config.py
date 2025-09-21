from pydantic import BaseModel

from .home_assistant import HomeAssistantConfig


class AskConfig(BaseModel):
    ask_server_url: str
    home_assistant_config: HomeAssistantConfig
