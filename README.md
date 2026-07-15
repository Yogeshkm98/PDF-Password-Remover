# PDF Password Remover

A Streamlit app for removing password protection from PDF files when you know the correct password.

## Features

- Upload one or more password-protected PDF files.
- Use the same password for all files or enter a different password per file.
- Download unlocked PDFs individually.
- Download all successful outputs as a ZIP file.
- Processes files on the machine or server running the app.

## Requirements

- Python 3.10 or newer
- Streamlit
- pypdf

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run Password_Remover.py
```

## Usage

1. Upload one or more PDF files.
2. Select whether the files share one password or use different passwords.
3. Enter the correct password.
4. Click **Remove Password Protection**.
5. Download the unlocked PDF files.

## Important

Use this tool only for PDF files that you own or are authorized to modify.

