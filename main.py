import fitz  # PyMuPDF

def read_text_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = file.read()
            return data.splitlines()[1:]
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


def highlight_texts_in_pdf(input_pdf_path, output_pdf_path, search_texts):
    doc = fitz.open(input_pdf_path)
    
    for page in doc:
        for text in search_texts:
            if not text.strip():  # skip empty lines
                continue

            try:
                text_instances = page.search_for(text)
                if not text_instances:
                    continue

                for inst in text_instances:
                    highlight = page.add_highlight_annot(inst)
                    highlight.set_colors(stroke=(0, 1, 0))
                    highlight.update()
            except Exception as e:
                print(f"Error highlighting '{text}': {e}")

    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()
    print(f"Texts {search_texts} highlighted and saved to {output_pdf_path}")


def main():
    input_pdf_path = 'ARSH ENT ESIC ECR JUNE-2025 VNS.pdf'
    output_pdf_path = 'highlighted_output.pdf'
    text_file_path = 'text.txt'

    search_texts = read_text_file(text_file_path)
    if search_texts:
        highlight_texts_in_pdf(input_pdf_path, output_pdf_path, search_texts)

main()
