# Smart Invoice Agent

Simple Python project that extracts data from receipt images and PDF files.

## What it does

- Reads a receipt image with OCR
- Reads a PDF receipt
- Uses Ollama to extract structured data
- Saves results to a local SQLite database
- Shows saved receipts in a small web UI

## Setup

Clone the project:

```powershell
git clone https://github.com/raufhalila/smart-invoice-agent.git
cd smart-invoice-agent
```

Create a virtual environment and install packages:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Requirements

You also need these installed on your computer:

- Ollama
- Tesseract OCR

Make sure Ollama is running and the model is available:

```powershell
ollama pull llama3
ollama serve
```

For image OCR on Windows, Tesseract should be installed here:

```txt
C:\Program Files\Tesseract-OCR\tesseract.exe
```

## Test the project

Test with the sample image:

```powershell
python main.py samples\receipt.jpg
```

Test with the sample PDF:

```powershell
python main.py samples\receipt.pdf
```

Open the web UI:

```powershell
python main.py ui
```

## Expected result

The program should print extracted receipt data and save it to the database.

The UI should open at:

```txt
http://127.0.0.1:8000
```
