from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from backend.chain_of_thought import analyze_query_with_chain_of_thought
import shutil
import os

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/analyze/")
async def analyze(
    query: str = Form(...),
    vector_file: UploadFile = None,
    raster_file: UploadFile = None
):
    vector_path = None
    raster_path = None

    # Save uploaded files if any
    if vector_file:
        vector_path = os.path.join(UPLOAD_DIR, vector_file.filename)
        with open(vector_path, "wb") as f:
            shutil.copyfileobj(vector_file.file, f)

    if raster_file:
        raster_path = os.path.join(UPLOAD_DIR, raster_file.filename)
        with open(raster_path, "wb") as f:
            shutil.copyfileobj(raster_file.file, f)

    # Run the chain of thought analysis
    result = analyze_query_with_chain_of_thought(query, vector_path, raster_path)

    # ✅ Always return proper JSON structure
    return {
        "result": {
            "chain_of_thought": result.get("reasoning", "No reasoning provided by model."),
            "output": result.get("final_result", "⚠️ No output found.")
        }
    }
