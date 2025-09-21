import json
from .status import Status
from .tool_info import (
    ToolType,
    ToolInfo,
    ToolFunction
)


class Tool:

    NAME = "base_tool"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name="base_tool",
            description="Base \"Tool\" class"
        )
    )

    @classmethod
    def invoke(cls, *args, **kwargs):
        return {
            "status": Status.FAILURE,
            "reason": "Base \"Tool\" cannot be invoked"
        }

    @classmethod
    def get_info(cls):
        info_dict = json.loads(cls.TOOL_INFO.model_dump_json())
        if not info_dict["function"]["parameters"]:
            del info_dict["function"]["parameters"]
        return info_dict
