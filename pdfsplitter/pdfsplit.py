import sys
import os
from PyPDF2 import PdfReader, PdfWriter

def main():
    if len(sys.argv) > 1:
        reader = PdfReader(sys.argv[1])
        writer = PdfWriter()
        for page_num in range(int(sys.argv[2]), int(sys.argv[3]) + 1): 
            writer.add_page(reader.pages[page_num])
        with open(f"{os.environ.get('PWD')}/{sys.argv[4]}.pdf", "wb") as output_pdf:
            writer.write(output_pdf)
    else:
        print("error")


main()