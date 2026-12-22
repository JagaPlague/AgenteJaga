// Interfaz de subida de archivos para JAGA
// Agrega este código al frontend de JAGA

const FileUploadInterface = {
    init: function() {
        this.createUploadButton();
        this.setupEventListeners();
    },
    
    createUploadButton: function() {
        const chatContainer = document.querySelector('.chat-container') || document.body;
        
        const uploadBtn = document.createElement('button');
        uploadBtn.id = 'jaga-upload-btn';
        uploadBtn.innerHTML = '📎 Adjuntar Archivo';
        uploadBtn.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            padding: 12px 20px;
            background: #4f46e5;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            z-index: 1000;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        `;
        
        chatContainer.appendChild(uploadBtn);
    },
    
    setupEventListeners: function() {
        const uploadBtn = document.getElementById('jaga-upload-btn');
        if (uploadBtn) {
            uploadBtn.addEventListener('click', () => this.openFilePicker());
        }
    },
    
    openFilePicker: function() {
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = '.*';
        input.onchange = (e) => this.handleFileUpload(e.target.files[0]);
        input.click();
    },
    
    handleFileUpload: async function(file) {
        if (!file) return;
        
        // Mostrar progreso
        this.showProgress('Analizando archivo...');
        
        try {
            const text = await file.text();
            const result = await this.sendFileToServer(file.name, text);
            this.showResult(result);
        } catch (error) {
            this.showError('Error al procesar el archivo: ' + error.message);
        }
    },
    
    sendFileToServer: async function(filename, content) {
        const response = await fetch('/api/tools', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                type: 'file_upload',
                filename: filename,
                content: content
            })
        });
        return await response.json();
    },
    
    showProgress: function(message) {
        // Crear o actualizar barra de progreso
        let progress = document.getElementById('jaga-progress');
        if (!progress) {
            progress = document.createElement('div');
            progress.id = 'jaga-progress';
            progress.style.cssText = `
                position: fixed;
                top: 20px;
                left: 50%;
                transform: translateX(-50%);
                background: #4f46e5;
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                z-index: 2000;
            `;
            document.body.appendChild(progress);
        }
        progress.textContent = message;
    },
    
    showResult: function(result) {
        const progress = document.getElementById('jaga-progress');
        if (progress) progress.remove();
        
        // Mostrar resultado en el chat
        const chatInput = document.querySelector('#chat-input') || document.createElement('input');
        chatInput.value = `[Archivo adjuntado: ${result.filename || 'archivo'}]\n${result.content || 'Contenido procesado'}`;
        chatInput.dispatchEvent(new Event('input', { bubbles: true }));
    },
    
    showError: function(message) {
        const progress = document.getElementById('jaga-progress');
        if (progress) {
            progress.textContent = message;
            progress.style.background = '#ef4444';
        }
    }
};

// Inicializar cuando el DOM esté listo
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => FileUploadInterface.init());
} else {
    FileUploadInterface.init();
}

// Exportar para uso global
window.FileUploadInterface = FileUploadInterface;