import tkinter as tk # Biblioteca estándar para interfaces gráficas
from PIL import Image, ImageTk  # Necesario para PNGs y Tkinter
import subprocess # Para lanzar aplicaciones del sistema
import platform # Para detectar el sistema operativo
import webbrowser # Para abrir URLs en el navegador predeterminado

# Funciones para lanzar aplicaciones 
def abrir_navegador():
    """Abre el navegador web predeterminado usando el módulo webbrowser."""
    print("Abriendo navegador...")
    sistema = platform.system()
    try:
        if sistema == "Windows":
            # Usamos webbrowser.open() que es más fiable en Windows
            webbrowser.open("https://google.com") 
        elif sistema == "Darwin": 
            subprocess.Popen(["open", "https://google.com"])
        else: # Linux
            subprocess.Popen(["xdg-open", "https://google.com"])
    except Exception as e:
        print(f"Error al abrir navegador: {e}")
def abrir_editor_texto():
    """Abre un editor de texto básico."""
    print("Abriendo editor de texto...")
    sistema = platform.system()
    try:
        if sistema == "Windows":
            # Comando más robusto: llama al shell de comandos para que lo lance
            subprocess.Popen("notepad", shell=True) 
        elif sistema == "Darwin": 
            subprocess.Popen(["open", "-a", "TextEdit"])
        else: # Linux
            try:
                subprocess.Popen(["gedit"])
            except FileNotFoundError:
                try:
                    subprocess.Popen(["xed"])
                except FileNotFoundError:
                    subprocess.Popen(["leafpad"])
    except Exception as e:
        print(f"Error al abrir editor: {e}")     

def abrir_terminal():
    """Abre una nueva ventana de terminal."""
    print("Abriendo terminal...")
    sistema = platform.system()
    try:
        if sistema == "Windows":
            # Usamos 'start cmd' para que se abra en una ventana nueva
            subprocess.Popen("start cmd", shell=True) 
        elif sistema == "Darwin":
            subprocess.Popen(["open", "-a", "Terminal"])
        else: # Linux
            try:
                subprocess.Popen(["gnome-terminal"])
            except FileNotFoundError:
                try:
                    subprocess.Popen(["konsole"])
                except FileNotFoundError:
                    subprocess.Popen(["xterm"])
    except Exception as e:
        print(f"Error al abrir terminal: {e}")

# Configuración de la Ventana Principal (GUI) 

ventana = tk.Tk()
ventana.title("Mi Shell Gráfico")
ventana.geometry("500x300")
ventana.resizable(False, False)
ventana.configure(bg="#4288F1")

titulo = tk.Label(
    ventana,
    text="Acceso Rápido a Herramientas",
    font=("Arial", 20, "bold"),
    bg="#4288F1",
    fg="#FFFFFF"
)
titulo.pack(pady=20)

frame_iconos = tk.Frame(ventana, bg="#4288F1")
frame_iconos.pack(pady=10)

# Cargar las imágenes
try:
    icon_size = (96, 96) 
    
    # 1. Navegador: Busca en la carpeta 'images/'
    img_raw_nav = Image.open("images/navegador_icon.png")
    img_raw_nav = img_raw_nav.resize(icon_size, Image.Resampling.LANCZOS)
    img_navegador = ImageTk.PhotoImage(img_raw_nav)

    # 2. Editor: Busca en la carpeta 'images/'
    img_raw_edit = Image.open("images/editor_icon.png")
    img_raw_edit = img_raw_edit.resize(icon_size, Image.Resampling.LANCZOS)
    img_editor = ImageTk.PhotoImage(img_raw_edit)

    # 3. Terminal: Busca en la carpeta 'images/'
    img_raw_term = Image.open("images/terminal_icon.png")
    img_raw_term = img_raw_term.resize(icon_size, Image.Resampling.LANCZOS)
    img_terminal = ImageTk.PhotoImage(img_raw_term)

except Exception as e:
    print("\n--- ¡ERROR FATAL AL CARGAR IMÁGENES! ---")
    print(f"El error fue: {e}")
    print("1. Verifica que la carpeta 'images' exista.")
    print("2. Verifica que los archivos .png estén dentro de la carpeta 'images'.")
    print("3. Asegúrate de tener 'Pillow' instalado (pip install pillow).")
    print("------------------------------------------\n")
    ventana.destroy()


# Crear los Botones con Imágenes

# Botón Navegador
btn_navegador = tk.Button(
    frame_iconos, image=img_navegador, command=abrir_navegador,
    compound="top", bg="#3C4B64", activebackground="#5A6C8C",
    relief="flat", bd=0, padx=10, pady=10
)
btn_navegador.grid(row=0, column=0, padx=15, pady=10)
label_navegador = tk.Label(frame_iconos, text="Navegador", bg="#2E3B4E", fg="#FFFFFF", font=("Arial", 10))
label_navegador.grid(row=1, column=0)

# Botón Editor de Texto
btn_editor = tk.Button(
    frame_iconos, image=img_editor, command=abrir_editor_texto,
    compound="top", bg="#3C4B64", activebackground="#5A6C8C",
    relief="flat", bd=0, padx=10, pady=10
)
btn_editor.grid(row=0, column=1, padx=15, pady=10)
label_editor = tk.Label(frame_iconos, text="Editor", bg="#2E3B4E", fg="#FFFFFF", font=("Arial", 10))
label_editor.grid(row=1, column=1)

# Botón Terminal
btn_terminal = tk.Button(
    frame_iconos, image=img_terminal, command=abrir_terminal,
    compound="top", bg="#3C4B64", activebackground="#5A6C8C",
    relief="flat", bd=0, padx=10, pady=10
)
btn_terminal.grid(row=0, column=2, padx=15, pady=10)
label_terminal = tk.Label(frame_iconos, text="Terminal", bg="#2E3B4E", fg="#FFFFFF", font=("Arial", 10))
label_terminal.grid(row=1, column=2)

# Iniciar el bucle principal de la aplicación
ventana.mainloop()