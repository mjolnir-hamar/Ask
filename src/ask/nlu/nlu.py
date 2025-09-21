import logging
from requests import post
from typing import List

from .tool_call_model import ToolCall
from ask.config.home_assistant import HomeAssistantConfig

from ask.tools import ALL_TOOLS


logger = logging.getLogger(__name__)

class NLU:

    SYSTEM_MESSAGE = {
        "role": "system",
        "content": "You are a smart home assistant who can control smart home devices on behalf of a user. Use the "
                   "tools below to accomplish the user's goal. DO NOT ASSUME A TOOL'S PARAMETERS. Always call a "
                   "querying tool to get names or IDs. DO NOT THINK VERY LONG OR HARD ABOUT THIS!"
    }


    def __init__(self, home_assistant_config: HomeAssistantConfig):
        self.home_assistant_config: HomeAssistantConfig = home_assistant_config

        self.tool_descriptions = [tool.get_info() for tool in ALL_TOOLS]

    def __call__(self, ask_server_url: str, user_message: str, tool_messages: List[ToolCall]):
        message = post(
            f"{ask_server_url}/nlu",
            json={
                "messages": self._render_messages(user_message, tool_messages),
                "tools": self.tool_descriptions
            }
        ).json()["message"]
        try:
            return ToolCall(**message["tool_calls"][0]["function"])
        except KeyError:
            return ToolCall(
                name="return_response",
                arguments={
                    "tts_response": message["content"]
                }
            )

    def _render_messages(self, user_message: str, tool_messages: List[ToolCall]):
        return [
            self.SYSTEM_MESSAGE,
            {"role": "user", "content": user_message},
            *[{"role": "tool", "content": tool_message.model_dump_json()} for tool_message in tool_messages]
        ]
