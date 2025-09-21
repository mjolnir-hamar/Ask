import logging

from ask.config import AskConfig
from ask.asr import ASR
from ask.nlu import NLU
from ask.tts import TTS

from ask.tools import ALL_TOOLS
from ask.nlu.tool_call_model import ToolCall


logging.basicConfig(
    format="%(asctime)s %(levelname)-8s %(message)s",
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

class Orchestrator:

    def __init__(self, config: AskConfig):
        self.config: AskConfig = config
        self.asr: ASR = ASR()
        self.nlu: NLU = NLU(self.config.home_assistant_config)
        self.TTS: TTS = TTS()

    def __call__(self, *args, **kwargs):

        logger.info("Calling ASR")
        transcription = self.asr(self.config.ask_server_url)
        logger.info(f"ASR result: \"{transcription}\"")
        logger.info("Calling NLU")
        tool_messages = []
        while True:
            tool_call = self.nlu(self.config.ask_server_url, transcription, tool_messages)
            logger.info(f"Tool call: {tool_call}")
            tool_cls = self._get_tool(tool_call)
            tool_call.return_value = tool_cls.invoke(
                **tool_call.arguments,
                home_assistant_config=self.config.home_assistant_config
            )
            logger.info(f"Tool call result: {tool_call}")
            tool_messages.append(tool_call)
            if tool_call.name == "return_response":
                self.TTS(self.config.ask_server_url, tool_call.arguments["tts_response"])
                break

    @staticmethod
    def _get_tool(tool_call: ToolCall):
        for tool in ALL_TOOLS:
            if tool.NAME == tool_call.name:
                return tool
        raise ValueError(tool_call.name)
