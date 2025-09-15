import fitz  # PyMuPDF

def highlight_texts_in_pdf(input_pdf_path, output_pdf_path, search_texts):
    doc = fitz.open(input_pdf_path)
    
    for text in search_texts:
        if not text.strip():  # skip empty lines
            continue

        found = False
        for page in doc:
            try:
                text_instances = page.search_for(text)
                if text_instances:
                    found = True
                    for inst in text_instances:
                        highlight = page.add_highlight_annot(inst)
                        highlight.set_colors(stroke=(0, 1, 0))
                        highlight.update()
            except Exception as e:
                print(f"Error highlighting '{text}': {e}")
        if not found:
            print(f"'{text}' not found in document.")

    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()
    print(f"Texts {search_texts} highlighted and saved to {output_pdf_path}")
# read data from text file
def read_text_file(text_file_path):
    with open(text_file_path, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]
read_bank = read_text_file("bank.txt")
read_pf= read_text_file("pf.txt")
read_esic = read_text_file("esic.txt")

# Example usage
highlight_texts_in_pdf("bank.pdf", "hdo3/hdo3-bank-statement-aug-2025.pdf", read_bank)
# highlight_texts_in_pdf("pf.pdf", "hdo3/hdo3-pf-ecr-aug-2025.pdf", read_pf)
# highlight_texts_in_pdf("esic.pdf", "hdo3/hdo3-esic-ecr-aug-2025.pdf", read_esic)
# '2810248794' not found in document.
# '2810531556' not found in document.
# '3417111497' not found in document.
# '2810562063' not found in document.