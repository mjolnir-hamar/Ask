from pydantic import BaseModel, Field


class AskServerNLUConfig(BaseModel):
    ollama_url: str
    model: str

class AskServerASRConfig(BaseModel):
    model: str

class AskServerTTSConfig(BaseModel):
    model: str

class AskServerConfig(BaseModel):
    nlu_config: AskServerNLUConfig
    asr_config: AskServerASRConfig
    tts_config: AskServerTTSConfig