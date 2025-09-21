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


class ChangeLightColor(HomeAssistantTool):

    NAME = "change_light_color"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name=NAME,
            description="Changes a light's color.",
            parameters=ToolParameters(
                type=ToolParameterType.OBJECT.value,
                properties={
                    "entity_id": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="Entity ID of the light to change color."
                    ),
                    "entity_type": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="The type or the entity (i.e. \"light\", \"switch\", etc.)"
                    ),
                    "color": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="The name of the color to change the light to (i.e. \"blue\", \"white\", etc.)"
                    )
                },
                required=["entity_id", "entity_type", "color"]
            )
        )
    )

    @classmethod
    def invoke(cls, *args, **kwargs):
        home_assistant_config: HomeAssistantConfig = kwargs.get("home_assistant_config")

        entity_type = kwargs.get("entity_type")
        entity_id = kwargs.get("entity_id")
        color = kwargs.get("color")
        post(
            f"{home_assistant_config.url}/api/services/{entity_type.lower()}/turn_on",
            headers=cls._set_home_assistant_api_headers(home_assistant_config.token_file),
            json={
                "entity_id": f"{entity_type.lower()}.{entity_id}",
                "color_name": color
            }
        )
        return {"status": Status.SUCCESS.value}
