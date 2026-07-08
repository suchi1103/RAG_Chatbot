# ======================================================================
# src/utils.py
# ======================================================================

# ------ DOCUMENT FILE UTILITIES ---------------------------------------
import os

# ------ PDF DIRECTORY SCANNER -----------------------------------------
def get_pdf_files(pdf_directory):
    pdf_files = []
    
    # Scan directory for any file ending with .pdf
    for file in os.listdir(pdf_directory):
        if file.endswith(".pdf"):
            pdf_files.append(
                os.path.join(
                    pdf_directory,
                    file    
                )
            )
    return pdf_files