import logging

from ..tool import Tool
from ..tool_info import (
    ToolType,
    ToolParameterType,
    ToolParameterPropertyType,
    ToolInfo,
    ToolFunction,
    ToolParameters,
    ToolParameterProperty
)


logger = logging.getLogger(__name__)

class ReturnResponse(Tool):

    NAME = "return_response"

    TOOL_INFO = ToolInfo(
        type=ToolType.FUNCTION.value,
        function=ToolFunction(
            name=NAME,
            description="Announces a TTS response back to the user when the user's request was accomplished.",
            parameters=ToolParameters(
                type=ToolParameterType.OBJECT.value,
                properties={
                    "tts_response": ToolParameterProperty(
                        type=ToolParameterPropertyType.STRING.value,
                        description="The TTS response to announce."
                    )
                },
                required=["tts_response"]
            )
        )
    )

    @classmethod
    def invoke(cls, *args, **kwargs):
        tts_response = kwargs.get("tts_response")
        logger.info(f"Announcing \"{tts_response}\"")
