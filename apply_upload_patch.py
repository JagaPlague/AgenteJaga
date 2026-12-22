import os

def apply_patch():
    file_path = "web/index.html"
    if not os.path.exists(file_path):
        print(f"Error: {file_path} no encontrado.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Añadir botón y input
    old_html = '        <div>\n          <button class="secondary" id="clear" type="button">Nueva conversación</button>\n        </div>'
    new_html = '        <div>\n          <button class="secondary" id="clear" type="button">Nueva conversación</button>\n          <button class="secondary" id="file-trigger" type="button" title="Adjuntar archivo">📎</button>\n          <input type="file" id="file-input" style="display:none" multiple>\n        </div>'
    
    if old_html in content:
        content = content.replace(old_html, new_html)
    else:
        print("No se pudo encontrar el bloque HTML para parchear.")
        return

    # Añadir lógica JS
    js_patch = """
    const fileTrigger = document.querySelector("#file-trigger");
    const fileInput = document.querySelector("#file-input");
    fileTrigger.addEventListener("click", () => fileInput.click());
    fileInput.addEventListener("change", (e) => {
        const files = e.target.files;
        if (files.length > 0) {
            // Aquí deberías añadir la lógica para enviar los archivos al backend
            console.log("Archivos seleccionados:", files);
            // Mostrar mensaje amigable en la UI
            const messageEl = document.createElement('div');
            messageEl.textContent = "Archivos seleccionados. Enviando al backend...";
            messageEl.style.cssText = "position: fixed; top: 20px; left: 50%; transform: translateX(-50%); background: #4f46e5; color: white; padding: 10px 20px; border-radius: 6px; z-index: 2000;";
            document.body.appendChild(messageEl);
            setTimeout(() => messageEl.remove(), 3000);
        }
    });
    // Drag and drop
    const dropArea = document.querySelector("#chat-form");
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, (e) => {
            e.preventDefault();
            e.stopPropagation();
        }, false);
    });
    dropArea.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        if (files.length > 0) {
            console.log("Archivos arrastrados:", files);
            alert("Subida de archivos aún no implementada en el backend.");
        }
    }, false);
    """
    
    # Insertar JS antes del cierre del script
    if "</script>" in content:
        content = content.replace("</script>", js_patch + "\n  </script>")
    else:
        print("No se pudo encontrar el bloque script.")
        return

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Parche aplicado correctamente. Por favor, recarga la página.")

if __name__ == "__main__":
    apply_patch()
