import sys
from pathlib import Path

from database import init_db, save_receipt
from normalize import normalize_data


def print_usage():
    print("Usage:")
    print("  python main.py <file>")
    print("  python main.py ui")
    print("  python main.py web")


def print_text_block(title, text):
    print(f"\n=== {title} ===\n")
    print(text)


def print_data_block(title, data):
    print(f"\n=== {title} ===\n")

    for key, value in data.items():
        print(f"{key}: {value}")


def open_ui():
    from ui import start_ui

    start_ui()


def get_image_data(file_path):
    from llm import extract_with_ollama
    from ocr import extract_text
    from preprocess import get_clean_lines

    raw_text = extract_text(file_path)
    clean_text = "\n".join(get_clean_lines(raw_text))
    data = extract_with_ollama(clean_text)

    print_text_block("FILE TYPE", "IMAGE")
    print_text_block("STEP 1: RAW OCR TEXT", raw_text)
    print_text_block("STEP 2: CLEAN TEXT", clean_text)
    return data


def get_pdf_data(file_path):
    from pdf_llm import extract_from_pdf

    print_text_block("FILE TYPE", "PDF")
    return extract_from_pdf(file_path)


def process_file(file_path):
    if file_path.suffix.lower() == ".pdf":
        raw_data = get_pdf_data(file_path)
    else:
        raw_data = get_image_data(file_path)

    data = normalize_data(raw_data)
    print_data_block("RAW EXTRACTED DATA", raw_data)
    print_data_block("NORMALIZED DATA", data)
    save_receipt(file_path.name, data)
    print("\nSaved to database.")


def main():
    init_db()

    if len(sys.argv) < 2:
        print_usage()
        return

    command = sys.argv[1].lower()

    if command == "ui":
        open_ui()
        return

    if command == "web":
        open_ui()
        return

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return

    process_file(file_path)


if __name__ == "__main__":
    main()
