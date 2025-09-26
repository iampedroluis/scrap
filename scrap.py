from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

# Configurar opciones de Chrome para modo headless
options = Options()
options.add_argument("--headless")  # Ejecutar sin abrir ventana
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")  # Para que carguen todos los elementos

# Inicializar navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Abrir la página
driver.get("https://fitcron.com/exercises")
time.sleep(5)  # Esperar a que cargue el contenido dinámico

# Buscar todos los ejercicios
ejercicios = driver.find_elements(By.CLASS_NAME, "view-item")

# Lista para guardar los datos
data = []

for e in ejercicios:
    nombre = e.get_attribute("data-name")
    tipo = e.get_attribute("data-exercise-type")
    musculo_principal = e.get_attribute("data-main-muscle")
    dificultad = e.get_attribute("data-difficulty")
    musculos_involucrados = e.get_attribute("data-involved-muscles")
    equipamiento = e.get_attribute("data-equipment")
    

    # Obtener la URL del gif o imagen
    img_tag = e.find_element(By.TAG_NAME, "img")
    img_url = img_tag.get_attribute("src")
    
    # Separar los músculos involucrados en lista
    musculos_lista = [m.strip() for m in musculos_involucrados.split(",")]
    
    # Guardar en la lista de datos
    for musculo in musculos_lista:
        data.append({
            "Nombre": nombre,
            "Tipo": tipo,
            "Músculo principal": musculo_principal,
            "Músculo involucrado": musculo,
            "Dificultad": dificultad,
            "Equipamiento": equipamiento,
            "GIF/Imagen": img_url
        })

# Crear DataFrame y guardar en CSV
df = pd.DataFrame(data)
df.to_csv("ejercicios_fitcron.csv", index=False, encoding="utf-8-sig")


print("Scraping completado en modo headless. Archivo 'ejercicios_fitcron.csv' generado.")

# Cerrar navegador
driver.quit()
