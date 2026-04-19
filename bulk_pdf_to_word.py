import os
import sys
from pdf2docx import Converter

def convert_folder(input_folder):
    output_folder = os.path.join(input_folder, "converted")
    os.makedirs(output_folder, exist_ok=True)

    for file in os.listdir(input_folder):
        if file.lower().endswith(".pdf"):
            pdf_path = os.path.join(input_folder, file)
            docx_path = os.path.join(output_folder, file.replace(".pdf", ".docx"))

            print(f"Converting {file}...")
            cv = Converter(pdf_path)
            cv.convert(docx_path)
            cv.close()

    print("✅ Conversion completed!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        convert_folder(sys.argv[1])
    else:
        print("Usage: python bulk_pdf_to_word.py <folder_path>")