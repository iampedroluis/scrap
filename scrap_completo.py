from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd
import json

# Cargar información de músculos
with open("musculos.json", "r", encoding="utf-8") as f:
    musculos_info = json.load(f)


def encontrar_detalle_musculo(musculo_nombre):
    """
    Busca información detallada del músculo en el JSON
    """
    detalles = []

    # Función recursiva para buscar en el JSON anidado
    def buscar_en_json(data, musculo_buscado, ruta=[]):
        for key, value in data.items():
            nueva_ruta = ruta + [key]
            if isinstance(value, dict):
                # Si es un diccionario, continuar buscando
                buscar_en_json(value, musculo_buscado, nueva_ruta)
            else:
                # Si es una cadena (descripción), verificar si coincide
                if (
                    musculo_buscado.lower() in key.lower()
                    or key.lower() in musculo_buscado.lower()
                ):
                    detalles.append(
                        {
                            "grupo_muscular": nueva_ruta[0] if nueva_ruta else "",
                            "musculo_especifico": key,
                            "funcion": value,
                            "ruta_completa": " > ".join(nueva_ruta),
                        }
                    )

    buscar_en_json(musculos_info, musculo_nombre)
    return detalles


# Configurar opciones de Chrome para modo headless
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")

# Inicializar navegador
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()), options=options
)

print("Iniciando scraping...")
driver.get("https://fitcron.com/exercises")
time.sleep(5)

# Buscar todos los ejercicios
ejercicios = driver.find_elements(By.CLASS_NAME, "view-item")

# Lista para guardar los datos
data = []
ejercicios_procesados = 0

for e in ejercicios:
    nombre = e.get_attribute("data-name")
    tipo = e.get_attribute("data-exercise-type")
    musculo_principal = e.get_attribute("data-main-muscle")
    dificultad = e.get_attribute("data-difficulty")
    musculos_involucrados = e.get_attribute("data-involved-muscles")
    equipamiento = e.get_attribute("data-equipment")

    # Obtener la URL del gif o imagen
    try:
        img_tag = e.find_element(By.TAG_NAME, "img")
        img_url = img_tag.get_attribute("src")
    except:
        img_url = "No disponible"

    # Separar los músculos involucrados en lista
    musculos_lista = [m.strip() for m in musculos_involucrados.split(",")]

    # Para cada músculo involucrado, buscar detalles específicos
    for musculo in musculos_lista:
        detalles_musculo = encontrar_detalle_musculo(musculo)

        if detalles_musculo:
            # Si encontramos detalles específicos, crear una fila para cada detalle
            for detalle in detalles_musculo:
                data.append(
                    {
                        "Ejercicio": nombre,
                        "Tipo": tipo,
                        "Músculo principal": musculo_principal,
                        "Músculo involucrado": musculo,
                        "Grupo muscular": detalle["grupo_muscular"],
                        "Parte específica": detalle["musculo_especifico"],
                        "Función": detalle["funcion"],
                        "Ruta completa": detalle["ruta_completa"],
                        "Dificultad": dificultad,
                        "Equipamiento": equipamiento,
                        "GIF/Imagen": img_url,
                    }
                )
        else:
            # Si no encontramos detalles específicos, crear fila básica
            data.append(
                {
                    "Ejercicio": nombre,
                    "Tipo": tipo,
                    "Músculo principal": musculo_principal,
                    "Músculo involucrado": musculo,
                    "Grupo muscular": musculo,
                    "Parte específica": "General",
                    "Función": "Función general del músculo",
                    "Ruta completa": musculo,
                    "Dificultad": dificultad,
                    "Equipamiento": equipamiento,
                    "GIF/Imagen": img_url,
                }
            )

    ejercicios_procesados += 1
    if ejercicios_procesados % 50 == 0:
        print(f"Procesados {ejercicios_procesados} ejercicios...")

print(f"Scraping completado. Total de ejercicios procesados: {ejercicios_procesados}")

# Crear DataFrame
df = pd.DataFrame(data)

# Crear un Excel con múltiples hojas
with pd.ExcelWriter("ejercicios_fitcron_completo.xlsx", engine="openpyxl") as writer:
    # Hoja principal con todos los datos
    df.to_excel(writer, sheet_name="Ejercicios Completos", index=False)

    # Hoja resumen por grupo muscular
    resumen_grupos = (
        df.groupby(["Grupo muscular", "Parte específica"])
        .agg({"Ejercicio": "count", "Función": "first"})
        .reset_index()
    )
    resumen_grupos.columns = [
        "Grupo muscular",
        "Parte específica",
        "Cantidad ejercicios",
        "Función",
    ]
    resumen_grupos.to_excel(writer, sheet_name="Resumen por Grupo", index=False)

    # Hoja de ejercicios por dificultad
    por_dificultad = (
        df.groupby(["Dificultad", "Grupo muscular"]).size().reset_index(name="Cantidad")
    )
    por_dificultad.to_excel(writer, sheet_name="Por Dificultad", index=False)

    # Hoja de ejercicios por equipamiento
    por_equipamiento = (
        df.groupby(["Equipamiento", "Grupo muscular"])
        .size()
        .reset_index(name="Cantidad")
    )
    por_equipamiento.to_excel(writer, sheet_name="Por Equipamiento", index=False)

print("Excel generado: 'ejercicios_fitcron_completo.xlsx'")
print(f"Total de filas en el dataset: {len(df)}")
print(f"Grupos musculares únicos: {df['Grupo muscular'].nunique()}")
print(f"Partes específicas únicas: {df['Parte específica'].nunique()}")

# Mostrar algunos estadísticos
print("\n--- ESTADÍSTICAS ---")
print("Top 5 grupos musculares con más ejercicios:")
print(df["Grupo muscular"].value_counts().head())

print("\nTop 5 partes específicas con más ejercicios:")
print(df["Parte específica"].value_counts().head())

# Cerrar navegador
driver.quit()
