import os
import logging
import numpy as np
import soundfile as sf
import sounddevice as sd
from requests import post
from scipy.io import wavfile


logger = logging.getLogger(__name__)

class TTS:

    TEMP_FNAME = "tts_temp.wav"

    def __call__(self, ask_server_url: str, tts_string: str):

        logger.info(f"Generating TTS audio for text \"{tts_string}\"")

        synth_speech = post(
            f"{ask_server_url}/tts",
            json={"tts_string": tts_string}
        ).json()

        wavfile.write(
            self.TEMP_FNAME,
            rate=synth_speech["sampling_rate"],
            data=np.array(synth_speech["audio_array"]).astype(np.int16)
        )

        logger.info("Playing TTS")
        data, fs = sf.read(self.TEMP_FNAME, dtype="float32")
        sd.play(data, fs)
        sd.wait()

        logger.info(f"Deleting temp file \"{self.TEMP_FNAME}\"")
        os.remove(self.TEMP_FNAME)
