from pdf2docx import parse

def convert_pdf_to_docx(pdf_file, docx_file):
    """Convert a PDF file to DOCX format.

    Args:
        pdf_file: Path to input PDF file
        docx_file: Path to output DOCX file
    """
    parse(pdf_file, docx_file)
    print(f"Converted {pdf_file} to {docx_file}")

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python convert.py <input.pdf> <output.docx>")
        sys.exit(1)

    input_pdf = sys.argv[1]
    output_docx = sys.argv[2]

    convert_pdf_to_docx(input_pdf, output_docx)
