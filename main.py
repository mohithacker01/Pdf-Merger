from pypdf import PdfWriter

merger = PdfWriter()

pdfs = []
n = int(input("Enter number of pdfs to merge: "))

for i in range(n):
    name = input(f"Enter the name of pdf {i+1}: ")
    pdfs.append(name)

for pdf in pdfs:
    merger.append(pdf)

merger.write("out-basic.pdf")
merger.close()

print("✅ PDFs merged successfully into out-basic.pdf")
