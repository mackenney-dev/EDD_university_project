"""
Utilidades para el manejo de imágenes de vehículos
"""
import os
from PIL import Image, ImageTk
from src.config import IMAGE_MAPPING


def cargar_imagen_vehiculo(marca, modelo):
    """Cargar imagen del vehículo desde la carpeta fotos"""
    # Intentar diferentes combinaciones de nombres
    posibles_claves = [
        modelo.lower().replace(' ', '').replace('-', '').strip(),
        modelo.lower().replace(' ', '').strip(),
        modelo.lower().strip(),
        marca.lower().strip()
    ]
    
    for clave in posibles_claves:
        if clave in IMAGE_MAPPING:
            ruta = os.path.join("fotos", IMAGE_MAPPING[clave])
            if os.path.exists(ruta):
                try:
                    img = Image.open(ruta).resize((200, 140), Image.Resampling.LANCZOS)
                    return ImageTk.PhotoImage(img)
                except Exception as e:
                    print(f"Error cargando imagen {ruta}: {e}")
                    continue
    
    # Si no se encuentra mapeo específico, intentar nombres directos
    nombres_directos = [
        f"{modelo.lower().replace(' ', '').replace('-', '').strip()}.png",
        f"{modelo.lower().replace(' ', '').strip()}.png",
        f"{marca.lower()}.png"
    ]
    
    for nombre in nombres_directos:
        ruta = os.path.join("fotos", nombre)
        if os.path.exists(ruta):
            try:
                img = Image.open(ruta).resize((200, 140), Image.Resampling.LANCZOS)
                return ImageTk.PhotoImage(img)
            except Exception as e:
                print(f"Error cargando imagen {ruta}: {e}")
                continue
    
    # Si no se encuentra ninguna imagen, usar imagen por defecto
    imagen_por_defecto = "honda.png"  # Usar una imagen que sabemos que existe
    ruta_defecto = os.path.join("fotos", imagen_por_defecto)
    if os.path.exists(ruta_defecto):
        try:
            img = Image.open(ruta_defecto).resize((200, 140), Image.Resampling.LANCZOS)
            print(f"Usando imagen por defecto para {marca} {modelo}")
            return ImageTk.PhotoImage(img)
        except Exception as e:
            print(f"Error cargando imagen por defecto: {e}")
    
    print(f"Imagen no encontrada para {marca} {modelo}")
    return None
