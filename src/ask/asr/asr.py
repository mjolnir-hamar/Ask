import os
import logging
import sounddevice as sd
from requests import post
from scipy.io.wavfile import write


logger = logging.getLogger(__name__)

class ASR:

    SAMPLE_RATE = 16000
    SECONDS_TO_RECORD = 5
    CHANNELS = 1
    TEMP_FNAME = "asr_temp.wav"

    def __call__(self, ask_server_url: str):
        rec = sd.rec(
            int(self.SECONDS_TO_RECORD * self.SAMPLE_RATE),
            samplerate=self.SAMPLE_RATE,
            channels=self.CHANNELS
        )
        logger.info("Recording...")
        sd.wait()
        logger.info("Done recording")
        write(self.TEMP_FNAME, self.SAMPLE_RATE, rec)
        logger.info(f"Saved recording to \"{self.TEMP_FNAME}\"")
        transcription = post(
            f"{ask_server_url}/asr",\
            files={"file": open(self.TEMP_FNAME, "rb")}
        ).json()["transcription"]
        logger.info(f"Deleting temp file \"{self.TEMP_FNAME}\"")
        os.remove(self.TEMP_FNAME)
        return transcription
