import asyncio
import os
import re
import shutil

import fitz
import pytesseract
from pdf2image import convert_from_path

from fastapi import FastAPI, File, UploadFile

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Chao mung ban den voi Ebook2LateX!"}


@app.get("/multiply/{number}")
def multiply_number(number: int):
    return {"original": number, "result": number * 10}


@app.get("/shoes/")
def get_shoes(brand: str, size: int):
    return {
        "message": f"Bạn muốn mua giày {brand} kích thước {size} đúng không?"
    }


@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return {"error": "File không phải định dạng PDF."}

    uploads_dir = os.path.join(os.path.dirname(__file__), "uploads")
    os.makedirs(uploads_dir, exist_ok=True)
    file_path = os.path.join(uploads_dir, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    await asyncio.sleep(2)

    document = fitz.open(file_path)
    text_content = "\n".join(page.get_text() for page in document)
    document.close()

    patterns = [
        r"\$\$(.*?)\$\$",
        r"\$(.*?)\$",
        r"\\\\\((.*?)\\\\\)",
        r"\\\\\[(.*?)\\\\\]",
    ]
    formulas = []
    for pattern in patterns:
        formulas.extend(re.findall(pattern, text_content, flags=re.DOTALL))

    formulas = [formula.strip() for formula in formulas if formula.strip()]

    if not formulas:
        try:
            images = convert_from_path(file_path)
            ocr_text = "\n".join(pytesseract.image_to_string(image) for image in images)
            for pattern in patterns:
                formulas.extend(re.findall(pattern, ocr_text, flags=re.DOTALL))
            formulas = [formula.strip() for formula in formulas if formula.strip()]
        except Exception:
            pass

    message = "Đã trích xuất thành công"
    if not formulas:
        message = (
            "Không tìm thấy công thức. PDF có thể là dạng scan ảnh hoặc không chứa LaTeX."
        )

    return {
        "filename": file.filename,
        "message": message,
        "formulas": formulas,
    }
