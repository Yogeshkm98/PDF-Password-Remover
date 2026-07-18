# 🔓 PDF Password Remover

A simple and user-friendly **Streamlit** application that removes password protection from PDF files using the correct password.

This project supports batch processing, allowing you to unlock multiple PDF files at once and download them individually or as a ZIP archive.

---

## ✨ Features

- 🔓 Remove password protection from PDF files
- 📂 Upload one or multiple PDFs
- 🔑 Supports a single password for all PDFs
- 🔑 Supports different passwords for each PDF
- 📦 Batch PDF processing
- 📥 Download unlocked PDFs individually
- 📁 Download all processed PDFs as a ZIP file
- 📊 Processing summary with success and failure statistics
- 🔒 Supports AES-encrypted PDF files
- ⚡ Built with Streamlit for an interactive web interface

---

## 📂 Project Structure

```text
PDF-PASSWORD-REMOVER/
│
├── .agents/
├── .venv/
├── .gitignore
├── LICENSE
├── Password Remover.py
├── README.md
└── requirements.txt
```

---

## 🛠️ Technologies Used

- Python
- Streamlit
- PyPDF
- Cryptography

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/PDF-PASSWORD-REMOVER.git
```

### 2. Navigate to the Project

```bash
cd PDF-PASSWORD-REMOVER
```

### 3. Create a Virtual Environment

#### Windows

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run "Password Remover.py"
```

The application will automatically open in your default browser.

---

## 📖 How to Use

1. Upload one or more password-protected PDF files.
2. Select your preferred password mode.
3. Enter the correct password.
4. Click **Remove Password Protection**.
5. Download the unlocked PDF files.

---

## 🔒 AES Encryption Support

Many modern PDF files use **AES-128** or **AES-256** encryption.

This project supports AES-encrypted PDFs through the **cryptography** package.

If you receive an error similar to:

```text
cryptography>=3.1 is required for AES algorithm
```

install or upgrade the required packages:

```bash
pip install --upgrade pypdf cryptography
```

---

## 📋 Requirements

- Python 3.10 or later
- Streamlit
- PyPDF
- Cryptography

---

## ⚠️ Disclaimer

This application is intended for PDF files that you own or are authorized to modify.

It does **not** crack, bypass, or recover unknown passwords. A valid password is required to decrypt protected PDF files.

---

## 🚀 Future Improvements

- 📉 PDF Compression
- 📄 Merge PDFs
- ✂ Split PDFs
- 🔄 Rotate Pages
- 💧 Watermark PDFs
- 🖼️ PDF to Image Conversion
- 📝 Extract Text
- 📑 Rearrange Pages

---

## 🤝 Contributing

Contributions, bug reports, and feature requests are welcome.

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub. It helps others discover the project and supports future development.