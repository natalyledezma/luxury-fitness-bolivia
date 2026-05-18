import fitz
import os

pdf_path = r"c:\Users\PC\Desktop\antigravity\proyectolandingnat\LF-OFICIAL 2026.pdf"
output_dir = r"c:\Users\PC\Desktop\antigravity\proyectolandingnat\imagenes_productos"

os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)
img_count = 0

page_names = {
    0: "portada",
    1: "conjuntos_cortos_0-25",
    2: "conjuntos_cortos_0-33",
    3: "conjuntos_largos_0-28",
    4: "enterizo_corto_0-27",
    5: "conjunto_largo_0-03",
    6: "conjunto_largo_0-05",
    7: "conjuntos_largos_0-52",
    8: "conjuntos_largos_0-35",
    9: "conjuntos_especiales_0-07",
    10: "set_especial_0-02",
    11: "sets_especiales_0-55",
    12: "set_especial_0-32",
    13: "set_especial_0-43",
    14: "set_especial_0-41",
    15: "motivacional",
    16: "contacto",
}

for page_num in range(len(doc)):
    page = doc[page_num]
    images = page.get_images(full=True)

    page_label = page_names.get(page_num, f"pagina_{page_num+1}")

    print(f"Página {page_num+1} ({page_label}): {len(images)} imagen(es) encontrada(s)")

    for img_idx, img in enumerate(images):
        xref = img[0]
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        width = base_image["width"]
        height = base_image["height"]

        filename = f"{page_label}.{image_ext}"
        if len(images) > 1:
            filename = f"{page_label}_{img_idx+1}.{image_ext}"

        filepath = os.path.join(output_dir, filename)
        with open(filepath, "wb") as f:
            f.write(image_bytes)

        print(f"  -> Guardado: {filename} ({width}x{height}px)")
        img_count += 1

doc.close()
print(f"\nTotal: {img_count} imagen(es) extraida(s) en '{output_dir}'")
