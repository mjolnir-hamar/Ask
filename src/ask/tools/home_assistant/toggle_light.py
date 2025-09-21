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


class ToggleLight(HomeAssistantTool):

    NAME = "toggle_light"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name=NAME,
            description="Turns a light or light switch on or off.",
            parameters=ToolParameters(
                type=ToolParameterType.OBJECT.value,
                properties={
                    "entity_id": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="Entity ID of the light or light switch to toggle."
                    ),
                    "entity_type": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="The type or the entity (i.e. \"light\", \"switch\", etc.)"
                    )
                },
                required=["entity_id", "entity_type"]
            )
        )
    )

    @classmethod
    def invoke(cls, *args, **kwargs):
        home_assistant_config: HomeAssistantConfig = kwargs.get("home_assistant_config")

        entity_type = kwargs.get("entity_type")
        entity_id = kwargs.get("entity_id")
        post(
            f"{home_assistant_config.url}/api/services/{entity_type.lower()}/toggle",
            headers=cls._set_home_assistant_api_headers(home_assistant_config.token_file),
            json={
                "entity_id": f"{entity_type.lower()}.{entity_id}"
            }
        )
        return {"status": Status.SUCCESS.value}
