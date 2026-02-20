from fastapi import FastAPI, UploadFile, File, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import csv
import io

app = FastAPI()

# ✅ CORS MUST allow everything for validators
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],   # IMPORTANT
    allow_headers=["*"],
)

MAX_FILE_SIZE = 99 * 1024
VALID_EXTENSIONS = {".csv", ".json", ".txt"}
UPLOAD_TOKEN = "c5c6z61unw45vfck"


@app.post("/upload")
async def upload_file(
    request: Request,
    file: UploadFile = File(...),
    x_upload_token_5788: str = Header(...),
):
    # 1️⃣ Authentication
    if x_upload_token_5788 != UPLOAD_TOKEN:
        return JSONResponse(
            status_code=401,
            content={"detail": "Unauthorized"},
        )

    # 2️⃣ File type
    filename = file.filename
    ext = "." + filename.split(".")[-1].lower()

    if ext not in VALID_EXTENSIONS:
        return JSONResponse(
            status_code=400,
            content={"detail": "Invalid file type"},
        )

    # 3️⃣ File size
    contents = await file.read()

    if len(contents) > MAX_FILE_SIZE:
        return JSONResponse(
            status_code=413,
            content={"detail": "File too large"},
        )

    # 4️⃣ CSV processing
    if ext == ".csv":
        decoded = contents.decode("utf-8")
        reader = csv.DictReader(io.StringIO(decoded))
        rows = list(reader)

        total_value = 0.0
        category_counts = {}

        for row in rows:
            if row.get("value"):
                total_value += float(row["value"])

            if row.get("category"):
                cat = row["category"]
                category_counts[cat] = category_counts.get(cat, 0) + 1

        return {
            "email": "22f3001317@ds.study.iitm.ac.in",
            "filename": filename,
            "rows": len(rows),
            "columns": reader.fieldnames,
            "totalValue": round(total_value, 2),
            "categoryCounts": category_counts,
        }

    return {
        "email": "22f3001317@ds.study.iitm.ac.in",
        "filename": filename,
        "message": "File validated successfully",
    }
