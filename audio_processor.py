from pydub import AudioSegment
from pydub.silence import split_on_silence
import os
import uuid

def remove_silence(file_path, aggressive=False):

    SILENCE_THRESHOLD = -38

    if aggressive:
        MIN_SILENCE_LEN = 250
        KEEP_SILENCE = 50
    else:
        MIN_SILENCE_LEN = 350
        KEEP_SILENCE = 80

    audio = AudioSegment.from_file(file_path)

    chunks = split_on_silence(
        audio,
        min_silence_len=MIN_SILENCE_LEN,
        silence_thresh=SILENCE_THRESHOLD,
        keep_silence=KEEP_SILENCE
    )

    final_audio = AudioSegment.empty()

    for chunk in chunks:
        final_audio += chunk

    output_filename = f"processed_{uuid.uuid4().hex}.mp3"
    output_path = os.path.join("temp", output_filename)

    final_audio.export(output_path, format="mp3")

    return output_path, len(audio), len(final_audio)
