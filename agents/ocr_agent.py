import pytesseract
from utils.preprocessing import preprocess_image
from PIL import Image
import numpy as np
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text(image_path):
    processed_img = preprocess_image(image_path)

    text = pytesseract.image_to_string(processed_img)

    return {
        "text": text,
        "confidence": None
    }