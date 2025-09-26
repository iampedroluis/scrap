from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Configurar opciones de Chrome para modo headless
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get("https://fitcron.com/exercises")
time.sleep(5)

ejercicios = driver.find_elements(By.CLASS_NAME, "view-item")

# Sets para guardar los músculos únicos
musculos_principales_set = set()
musculos_involucrados_set = set()

for e in ejercicios:
    musculo_principal = e.get_attribute("data-main-muscle")
    musculos_involucrados = e.get_attribute("data-involved-muscles")
    
    musculos_principales_set.add(musculo_principal)
    
    # Separar los músculos involucrados y añadir al set
    for m in musculos_involucrados.split(","):
        musculos_involucrados_set.add(m.strip())

# Mostrar resultados
print("Músculos principales únicos:")
print(sorted(musculos_principales_set))
print("\nMúsculos involucrados únicos:")
print(sorted(musculos_involucrados_set))

driver.quit()
