from ..tool import Tool
from ..tool_info import (
    ToolType,
    ToolInfo,
    ToolFunction
)
from ask.config.home_assistant import HomeAssistantConfig


class GetDevices(Tool):

    NAME = "get_devices"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name=NAME,
            description="Gets a list of the user's smart home devices. Devices can be lights, switches, security "
                        "systems, security system panels, ets."
        )
    )

    @classmethod
    def invoke(cls, *args, **kwargs):
        home_assistant_config: HomeAssistantConfig = kwargs.get("home_assistant_config")
        return [ha_entity.model_dump_json() for ha_entity in home_assistant_config.entities]
