from ..tool import Tool
from ..tool_info import (
    ToolType,
    ToolInfo,
    ToolFunction
)


class HomeAssistantTool(Tool):

    NAME = "home_assistant_tool"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name=NAME,
            description="Base \"Tool\" class"
        )
    )

    @staticmethod
    def _load_home_assistant_token(token_file):
        with open(token_file, "r") as _f:
            token = _f.read()
        return token

    @staticmethod
    def _set_home_assistant_api_headers(token_file):
        return {
            "Authorization": f"Bearer {HomeAssistantTool._load_home_assistant_token(token_file)}",
            "content-type": "application/json",
        }
