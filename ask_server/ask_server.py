import os
import sys
import yaml
import numpy as np
from requests import post
from transformers import pipeline
from flask import Flask, jsonify, request

from config import AskServerConfig


with open(sys.argv[1], "r") as _y:
    config: AskServerConfig = AskServerConfig(**yaml.safe_load(_y))

app = Flask(__name__)


@app.route("/nlu", methods=["POST"])
def nlu():
    if request.method == "POST":
        input_request = request.json

        output_request = post(
            config.nlu_config.ollama_url,
            json={
                "model": config.nlu_config.model,
                "keep_alive": 0,
                "stream": False,
                "messages": input_request["messages"],
                "tools": input_request["tools"]
            }
        )

        return jsonify({"message": output_request.json()["message"]})

@app.route("/asr", methods=["POST"])
def asr():
    if request.method == "POST":
        wavfile = request.files["file"]
        upload_fname = f"uploaded_audio.wav"
        wavfile.save(upload_fname)

        pipe = pipeline("automatic-speech-recognition", config.asr_config.model )
        transcription = pipe(upload_fname)["text"].strip()
        os.remove(upload_fname)
        del pipe

        return jsonify({"transcription": transcription})

@app.route("/tts", methods=["POST"])
def tts():
    if request.method == "POST":
        tts_string = request.json["tts_string"]
        pipe = pipeline("text-to-speech", config.tts_config.model)
        synth_speech = pipe(tts_string, forward_params={"do_sample": True})
        del pipe
        audio_array = ((synth_speech["audio"].squeeze() / 1.414) * 32767).astype(np.int16)

        return jsonify({
            "audio_array": audio_array.tolist(),
            "sampling_rate": synth_speech["sampling_rate"]
        })


if __name__ == "__main__":
    app.run(debug=True)
