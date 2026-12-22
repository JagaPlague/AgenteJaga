import PyPDF2

with open(r'C:\Users\josea\JAGA-cortex-omniroute-voz\JAGA-cortex-omniroute-voz\JAGA\JAGA - Configurar APIs con OmniRoute.pdf', 'rb') as f:
    reader = PyPDF2.PdfReader(f)
    for i, page in enumerate(reader.pages[:10]):
        text = page.extract_text()
        print(f"=== Página {i+1} ===")
        print(text[:2000] if text else "No se pudo extraer texto")