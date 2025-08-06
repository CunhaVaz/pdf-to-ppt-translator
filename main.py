import pdfplumber
from pptx import Presentation
from pptx.util import Inches
from deep_translator import GoogleTranslator
from pdf2image import convert_from_path
import pytesseract
import os
import shutil

# Caminhos
pdf_path = "ML_aula1_pt.pdf"
output_pptx = "Apresentacao_Traduzida.pptx"
temp_img_dir = "temp_imgs"

# Tradutor
translator = GoogleTranslator(source='auto', target='pt')
prs = Presentation()

# Criar diretório de imagens
if not os.path.exists(temp_img_dir):
    os.makedirs(temp_img_dir)

# Converter PDF para imagens
images = convert_from_path(pdf_path, dpi=150, output_folder=temp_img_dir)

# Processar cada página
with pdfplumber.open(pdf_path) as pdf:
    for i, (page, img) in enumerate(zip(pdf.pages, images)):
        # Texto extraído diretamente (formato digital)
        text = page.extract_text()
        if text:
            lines = text.strip().split('\n')
            title = lines[0] if lines else f"Slide {i+1}"
            content = "\n".join(lines[1:]) if len(lines) > 1 else ""
        else:
            title = f"Slide {i+1}"
            content = ""

        # OCR para texto dentro da imagem
        ocr_text = pytesseract.image_to_string(img, lang='eng')
        ocr_text_trad = translator.translate(ocr_text) if ocr_text.strip() else ""

        # Traduzir texto do slide (se existir)
        title_pt = translator.translate(title)
        content_pt = translator.translate(content) if content else ""

        # Criar slide
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = title_pt

        corpo_final = content_pt
        if ocr_text_trad:
            corpo_final += "\n\n[Texto da imagem traduzido:]\n" + ocr_text_trad

        slide.placeholders[1].text = corpo_final

        # Inserir imagem
        img_path = os.path.join(temp_img_dir, f"slide_{i+1}.jpg")
        img.save(img_path, "JPEG")
        slide.shapes.add_picture(img_path, Inches(5), Inches(1), width=Inches(3.5))

# Guardar apresentação
prs.save(output_pptx)
print("✅ Apresentação gerada com tradução de texto + imagem.")

# Limpar imagens temporárias
shutil.rmtree(temp_img_dir)
