import ctypes
import time

# Constantes para Windows API
SW_RESTORE = 9
HWND_TOPMOST = -2

user32 = ctypes.windll.user32

def get_explorer_windows():
    """Busca ventanas de Explorer"""
    windows = []
    def enum_windows_proc(hwnd, lParam):
        buf = ctypes.create_unicode_buffer(512)
        user32.GetWindowTextW(hwnd, buf, 512)
        class_name = ctypes.create_unicode_buffer(512)
        user32.GetClassNameW(hwnd, class_name, 512)
        if 'Cabinet' in class_name.value or 'Explore' in class_name.value:
            title = buf.value
            if 'Descargas' in title or 'Downloads' in title:
                windows.append((hwnd, title))
        return True
    
    enum_windows_proc_addr = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_int, ctypes.c_int)(enum_windows_proc)
    user32.EnumWindows(enum_windows_proc_addr, 0)
    return windows

def move_to_screen2(hwnd):
    """Mueve ventana a pantalla 2 (asumiendo 1920px de ancho)"""
    # Restaurar si está minimizada
    user32.ShowWindow(hwnd, SW_RESTORE)
    time.sleep(0.5)
    
    # Mover a posición x=1920, y=0 (pantalla 2)
    user32.SetWindowPos(hwnd, None, 1920, 0, 0, 0, 0x0001)
    print(f"Ventana {hwnd} movida a pantalla 2")

if __name__ == "__main__":
    windows = get_explorer_windows()
    if windows:
        for hwnd, title in windows:
            print(f"Encontrada ventana: {title} (HWND: {hwnd})")
            move_to_screen2(hwnd)
    else:
        print("No se encontró ventana de descargas. Asegúrate que esté abierta.")