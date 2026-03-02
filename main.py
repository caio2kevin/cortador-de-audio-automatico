from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import shutil
import os
from audio_processor import remove_silence

app = FastAPI()

UPLOAD_FOLDER = "temp"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.post("/upload")
async def upload_audio(
    file: UploadFile = File(...),
    mode: str = Form("natural")
):
    file_location = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    aggressive = True if mode == "aggressive" else False

    processed_file, original_len, final_len = remove_silence(file_location, aggressive)

    return {
        "download_url": f"/download/{os.path.basename(processed_file)}",
        "original_duration": round(original_len / 1000, 2),
        "new_duration": round(final_len / 1000, 2),
        "reduction_percent": round((1 - final_len/original_len) * 100, 1)
    }

@app.get("/download/{filename}")
def download_file(filename: str):
    file_path = os.path.join("temp", filename)
    return FileResponse(file_path, media_type="audio/mpeg", filename=filename)
