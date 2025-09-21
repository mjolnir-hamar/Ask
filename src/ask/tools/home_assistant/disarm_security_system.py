from requests import post

from .home_assistant_tool import HomeAssistantTool
from ..status import Status
from ..tool_info import (
    ToolType,
    ToolParameterType,
    ToolParameterPropertyType,
    ToolInfo,
    ToolFunction,
    ToolParameters,
    ToolParameterProperty
)
from ask.config.home_assistant import HomeAssistantConfig


class DisarmSecuritySystem(HomeAssistantTool):

    NAME = "disarm_security_system"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name=NAME,
            description="Disarms a security system either in \"home\" or \"away\" modes.",
            parameters=ToolParameters(
                type=ToolParameterType.OBJECT.value,
                properties={
                    "entity_id": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="Entity ID of the security system to disarm. This must be acquired by calling the "
                                    "get_devices tool."
                    ),
                },
                required=["entity_id"]
            )
        )
    )

    @classmethod
    def invoke(cls, *args, **kwargs):
        home_assistant_config: HomeAssistantConfig = kwargs.get("home_assistant_config")

        entity_id = kwargs.get("entity_id")
        post(
            f"{home_assistant_config.url}/api/services/alarm_control_panel/alarm_disarm",
            headers=cls._set_home_assistant_api_headers(home_assistant_config.token_file),
            json={
                "entity_id": f"alarm_control_panel.{entity_id}",
            }
        )
        return {"status": Status.SUCCESS.value}
