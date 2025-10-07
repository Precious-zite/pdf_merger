import PyPDF2
import glob
import os
import argparse

def merge_pdfs_from_folder(folder_path, output_pdf):
    pdf_files = sorted(glob.glob(os.path.join(folder_path, "*.pdf")))
    if not pdf_files:
        print("No PDF files found in the folder.")
        return

    pdf_writer = PyPDF2.PdfWriter()

    for pdf in pdf_files:
        with open(pdf, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)

    with open(output_pdf, 'wb') as output_file:
        pdf_writer.write(output_file)
    print(f"Merged PDFs from '{folder_path}' into '{output_pdf}'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Merge all PDF files in a folder.")
    parser.add_argument("folder_path", help="Path to the folder containing PDFs")
    parser.add_argument("output_pdf", help="Output merged PDF file path")
    args = parser.parse_args()

    merge_pdfs_from_folder(args.folder_path, args.output_pdf)
