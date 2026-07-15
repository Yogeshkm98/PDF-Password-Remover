import io
import zipfile
import streamlit as st
from pypdf import PdfReader, PdfWriter


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="PDF Password Remover",
    page_icon="🔓",
    layout="wide"
)


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        font-size: 18px;
        color: #777;
        margin-bottom: 30px;
    }

    .success-box {
        padding: 15px;
        border-radius: 10px;
        background-color: rgba(0, 200, 100, 0.1);
        margin-bottom: 10px;
    }

    .error-box {
        padding: 15px;
        border-radius: 10px;
        background-color: rgba(255, 0, 0, 0.1);
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# PDF PROCESSING FUNCTION
# ---------------------------------------------------------
def remove_pdf_password(uploaded_file, password):
    """
    Removes password protection from a PDF using the correct password.

    Returns:
        output_buffer: BytesIO object containing unlocked PDF
        page_count: Number of pages
    """

    uploaded_file.seek(0)

    reader = PdfReader(uploaded_file)

    # Check whether PDF is encrypted
    if reader.is_encrypted:

        decrypt_result = reader.decrypt(password)

        # 0 means password was incorrect
        if decrypt_result == 0:
            raise ValueError("Incorrect password")

    writer = PdfWriter()

    # Copy all pages
    for page in reader.pages:
        writer.add_page(page)

    # Copy metadata if available
    if reader.metadata:
        metadata = {
            key: str(value)
            for key, value in reader.metadata.items()
            if value is not None
        }

        try:
            writer.add_metadata(metadata)
        except Exception:
            pass

    output_buffer = io.BytesIO()
    writer.write(output_buffer)
    output_buffer.seek(0)

    return output_buffer, len(reader.pages)


# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------
if "processed_files" not in st.session_state:
    st.session_state.processed_files = []


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------
st.markdown(
    '<div class="main-title">🔓 PDF Password Remover</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Remove password protection from your PDFs using the correct password.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# FILE UPLOAD
# ---------------------------------------------------------
uploaded_files = st.file_uploader(
    "Upload Password-Protected PDF Files",
    type=["pdf"],
    accept_multiple_files=True,
    help="You can upload one or multiple PDF files."
)


# ---------------------------------------------------------
# PASSWORD OPTIONS
# ---------------------------------------------------------
if uploaded_files:

    st.divider()

    col1, col2 = st.columns([2, 1])

    with col1:

        password_mode = st.radio(
            "Password Mode",
            options=[
                "Same password for all PDFs",
                "Different password for each PDF"
            ],
            horizontal=True
        )

    with col2:

        st.metric(
            label="Uploaded PDFs",
            value=len(uploaded_files)
        )


    # -----------------------------------------------------
    # SAME PASSWORD MODE
    # -----------------------------------------------------
    passwords = {}

    if password_mode == "Same password for all PDFs":

        common_password = st.text_input(
            "Enter PDF Password",
            type="password",
            placeholder="Enter the password used for all PDFs"
        )

        for file in uploaded_files:
            passwords[file.name] = common_password


    # -----------------------------------------------------
    # DIFFERENT PASSWORD MODE
    # -----------------------------------------------------
    else:

        st.subheader("Enter Password for Each PDF")

        for file in uploaded_files:

            passwords[file.name] = st.text_input(
                f"Password for: {file.name}",
                type="password",
                key=f"password_{file.name}"
            )


    # -----------------------------------------------------
    # PROCESS BUTTON
    # -----------------------------------------------------
    st.divider()

    if st.button(
        "🔓 Remove Password Protection",
        type="primary",
        use_container_width=True
    ):

        st.session_state.processed_files = []

        progress_bar = st.progress(0)
        status_text = st.empty()

        total_files = len(uploaded_files)

        for index, uploaded_file in enumerate(uploaded_files):

            status_text.write(
                f"Processing **{uploaded_file.name}**..."
            )

            try:

                password = passwords.get(uploaded_file.name, "")

                unlocked_pdf, page_count = remove_pdf_password(
                    uploaded_file,
                    password
                )

                # Generate output filename
                original_name = uploaded_file.name

                if original_name.lower().endswith(".pdf"):
                    output_name = (
                        original_name[:-4] +
                        "_unlocked.pdf"
                    )
                else:
                    output_name = (
                        original_name +
                        "_unlocked.pdf"
                    )

                st.session_state.processed_files.append(
                    {
                        "original_name": original_name,
                        "output_name": output_name,
                        "data": unlocked_pdf.getvalue(),
                        "pages": page_count,
                        "status": "Success"
                    }
                )

            except ValueError:

                st.session_state.processed_files.append(
                    {
                        "original_name": uploaded_file.name,
                        "status": "Failed",
                        "error": "Incorrect password"
                    }
                )

            except Exception as error:

                st.session_state.processed_files.append(
                    {
                        "original_name": uploaded_file.name,
                        "status": "Failed",
                        "error": str(error)
                    }
                )

            progress = (index + 1) / total_files
            progress_bar.progress(progress)

        status_text.empty()

        st.success("PDF processing completed!")


# ---------------------------------------------------------
# RESULTS
# ---------------------------------------------------------
if st.session_state.processed_files:

    st.divider()

    st.header("📄 Processing Results")

    successful_files = [
        file
        for file in st.session_state.processed_files
        if file["status"] == "Success"
    ]

    failed_files = [
        file
        for file in st.session_state.processed_files
        if file["status"] == "Failed"
    ]


    # -----------------------------------------------------
    # SUMMARY METRICS
    # -----------------------------------------------------
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Files",
        len(st.session_state.processed_files)
    )

    col2.metric(
        "Successfully Unlocked",
        len(successful_files)
    )

    col3.metric(
        "Failed",
        len(failed_files)
    )


    # -----------------------------------------------------
    # INDIVIDUAL DOWNLOADS
    # -----------------------------------------------------
    if successful_files:

        st.subheader("✅ Unlocked PDFs")

        for index, file in enumerate(successful_files):

            col1, col2, col3 = st.columns(
                [4, 1, 2]
            )

            with col1:
                st.write(
                    f"📄 **{file['output_name']}**"
                )

            with col2:
                st.write(
                    f"{file['pages']} pages"
                )

            with col3:
                st.download_button(
                    label="⬇️ Download",
                    data=file["data"],
                    file_name=file["output_name"],
                    mime="application/pdf",
                    key=f"download_{index}",
                    use_container_width=True
                )


        # -------------------------------------------------
        # DOWNLOAD ALL AS ZIP
        # -------------------------------------------------
        if len(successful_files) > 1:

            zip_buffer = io.BytesIO()

            with zipfile.ZipFile(
                zip_buffer,
                "w",
                zipfile.ZIP_DEFLATED
            ) as zip_file:

                for file in successful_files:

                    zip_file.writestr(
                        file["output_name"],
                        file["data"]
                    )

            zip_buffer.seek(0)

            st.download_button(
                label="📦 Download All Unlocked PDFs as ZIP",
                data=zip_buffer.getvalue(),
                file_name="unlocked_pdfs.zip",
                mime="application/zip",
                type="primary",
                use_container_width=True
            )


    # -----------------------------------------------------
    # FAILED FILES
    # -----------------------------------------------------
    if failed_files:

        st.subheader("❌ Failed PDFs")

        for file in failed_files:

            st.error(
                f"{file['original_name']} — "
                f"{file['error']}"
            )


# ---------------------------------------------------------
# INFORMATION
# ---------------------------------------------------------
with st.expander("ℹ️ How This Tool Works"):

    st.markdown("""
    1. Upload one or multiple password-protected PDF files.
    2. Choose whether all PDFs use the same password or different passwords.
    3. Enter the correct password.
    4. Click **Remove Password Protection**.
    5. Download the unlocked PDF files individually or as a ZIP.

    **Privacy:** The files are processed by the machine or server where this
    Streamlit application is running.
    """)


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.divider()

st.caption(
    "🔐 Use this tool only for PDF files that you own or are authorized to modify."
)