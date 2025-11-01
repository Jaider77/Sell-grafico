# Mi Shell Gráfico

Pequeña aplicación gráfica en Python que provee accesos directos para abrir el navegador, un editor de texto y una terminal desde una interfaz simple con Tkinter.

## Contenido

- `shell_grafico.py` — Código principal (Tkinter + llamadas a procesos externos).
- `images/` — Carpeta opcional donde colocar los iconos (navegador_icon.png, editor_icon.png, terminal_icon.png).

## Requisitos

- Python 3.8 o superior
- (Opcional) Pillow para cargar y redimensionar imágenes PNG

Si no usas iconos, Pillow no es estrictamente necesario.

## Instalación rápida (Windows / PowerShell)

1. Instala dependencias (si vas a usar imágenes):

```powershell
python -m pip install --user -r requirements.txt
# o si no tienes requirements.txt:
python -m pip install --user Pillow
```

## Ejecutar la aplicación

Desde PowerShell, en la carpeta del proyecto:

```powershell
python shell_grafico.py
```

La ventana se abrirá. Si la carpeta `images/` existe y contiene `navegador_icon.png`, `editor_icon.png` y `terminal_icon.png`, los botones mostrarán esos iconos; si no, verás botones con texto.

## Añadir iconos

Si quieres iconos personalizados, crea una carpeta `images/` junto a `shell_grafico.py` y guarda dentro los archivos PNG con los nombres:

- `navegador_icon.png`
- `editor_icon.png`
- `terminal_icon.png`

Recomendado: tamaño aproximado 96×96 (el script redimensiona las imágenes automáticamente).

## Contribuir

1. Haz fork del repositorio.
2. Crea una rama nueva para tu cambio.
3. Abre un pull request describiendo los cambios.
