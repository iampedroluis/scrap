"""
SCRAPING COMPLETO DE EJERCICIOS FITCRON
========================================

Este script realiza un scraping completo de la página fitcron.com/exercises
y genera un Excel con información detallada sobre cada ejercicio, incluyendo:

1. Información básica del ejercicio (nombre, tipo, dificultad, etc.)
2. Músculos involucrados con detalles específicos
3. Funciones de cada parte del músculo
4. Múltiples hojas de análisis (resúmenes, estadísticas, etc.)

Autor: Asistente de IA
Fecha: Septiembre 2024
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd
import json
from datetime import datetime


class FitcronScraper:
    def __init__(self):
        """Inicializa el scraper con configuración optimizada"""
        self.musculos_info = self.cargar_info_musculos()
        self.driver = None
        self.datos = []

    def cargar_info_musculos(self):
        """Carga la información detallada de músculos desde el JSON"""
        try:
            with open("musculos.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            print(
                "⚠️  Archivo 'musculos.json' no encontrado. Se usará información básica."
            )
            return {}

    def configurar_navegador(self):
        """Configura el navegador Chrome en modo headless"""
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-logging")
        options.add_argument("--log-level=3")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), options=options
        )

    def encontrar_detalle_musculo(self, musculo_nombre):
        """Busca información detallada del músculo en el JSON"""
        if not self.musculos_info:
            return []

        detalles = []

        def buscar_en_json(data, musculo_buscado, ruta=[]):
            for key, value in data.items():
                nueva_ruta = ruta + [key]
                if isinstance(value, dict):
                    buscar_en_json(value, musculo_buscado, nueva_ruta)
                else:
                    # Búsqueda más flexible
                    musculo_lower = musculo_buscado.lower().strip()
                    key_lower = key.lower().strip()

                    if (
                        musculo_lower in key_lower
                        or key_lower in musculo_lower
                        or musculo_lower == key_lower
                    ):
                        detalles.append(
                            {
                                "grupo_muscular": (
                                    nueva_ruta[0] if nueva_ruta else musculo_buscado
                                ),
                                "musculo_especifico": key,
                                "funcion": value,
                                "ruta_completa": " > ".join(nueva_ruta),
                            }
                        )

        buscar_en_json(self.musculos_info, musculo_nombre)
        return detalles

    def procesar_ejercicio(self, elemento):
        """Procesa un elemento de ejercicio y extrae toda la información"""
        try:
            # Extraer atributos básicos
            nombre = elemento.get_attribute("data-name") or "Sin nombre"
            tipo = elemento.get_attribute("data-exercise-type") or "Desconocido"
            musculo_principal = (
                elemento.get_attribute("data-main-muscle") or "Desconocido"
            )
            dificultad = elemento.get_attribute("data-difficulty") or "0"
            musculos_involucrados = (
                elemento.get_attribute("data-involved-muscles") or ""
            )
            equipamiento = elemento.get_attribute("data-equipment") or "Ninguno"

            # Obtener imagen/gif
            try:
                img_tag = elemento.find_element(By.TAG_NAME, "img")
                img_url = img_tag.get_attribute("src") or "No disponible"
            except:
                img_url = "No disponible"

            # Procesar músculos involucrados
            musculos_lista = [
                m.strip() for m in musculos_involucrados.split(",") if m.strip()
            ]

            # Crear registros para cada músculo
            registros_ejercicio = []
            for musculo in musculos_lista:
                detalles_musculo = self.encontrar_detalle_musculo(musculo)

                if detalles_musculo:
                    for detalle in detalles_musculo:
                        registros_ejercicio.append(
                            {
                                "Ejercicio": nombre,
                                "Tipo": tipo,
                                "Músculo principal": musculo_principal,
                                "Músculo involucrado": musculo,
                                "Grupo muscular": detalle["grupo_muscular"],
                                "Parte específica": detalle["musculo_especifico"],
                                "Función": detalle["funcion"],
                                "Ruta completa": detalle["ruta_completa"],
                                "Dificultad": (
                                    int(dificultad) if dificultad.isdigit() else 0
                                ),
                                "Equipamiento": equipamiento,
                                "GIF/Imagen": img_url,
                            }
                        )
                else:
                    # Registro básico si no se encuentra detalle específico
                    registros_ejercicio.append(
                        {
                            "Ejercicio": nombre,
                            "Tipo": tipo,
                            "Músculo principal": musculo_principal,
                            "Músculo involucrado": musculo,
                            "Grupo muscular": musculo,
                            "Parte específica": "General",
                            "Función": "Función general del músculo",
                            "Ruta completa": musculo,
                            "Dificultad": (
                                int(dificultad) if dificultad.isdigit() else 0
                            ),
                            "Equipamiento": equipamiento,
                            "GIF/Imagen": img_url,
                        }
                    )

            return registros_ejercicio

        except Exception as e:
            print(f"⚠️  Error procesando ejercicio: {e}")
            return []

    def realizar_scraping(self):
        """Ejecuta el proceso completo de scraping"""
        print("🚀 Iniciando scraping de FitCron...")

        # Configurar navegador
        self.configurar_navegador()

        try:
            # Navegar a la página
            print("📂 Cargando página de ejercicios...")
            self.driver.get("https://fitcron.com/exercises")
            time.sleep(5)

            # Buscar ejercicios
            ejercicios = self.driver.find_elements(By.CLASS_NAME, "view-item")
            total_ejercicios = len(ejercicios)
            print(f"✅ Encontrados {total_ejercicios} ejercicios")

            # Procesar cada ejercicio
            for i, ejercicio in enumerate(ejercicios, 1):
                registros = self.procesar_ejercicio(ejercicio)
                self.datos.extend(registros)

                if i % 50 == 0:
                    print(f"📊 Procesados {i}/{total_ejercicios} ejercicios...")

            print(f"✅ Scraping completado: {len(self.datos)} registros generados")

        finally:
            if self.driver:
                self.driver.quit()

    def generar_excel(self, nombre_archivo="ejercicios_fitcron_completo.xlsx"):
        """Genera el archivo Excel con múltiples hojas de análisis"""
        if not self.datos:
            print("❌ No hay datos para generar Excel")
            return

        print("📈 Generando archivo Excel...")

        # Crear DataFrame principal
        df = pd.DataFrame(self.datos)

        # Generar Excel con múltiples hojas
        with pd.ExcelWriter(nombre_archivo, engine="openpyxl") as writer:
            # Hoja 1: Datos completos
            df.to_excel(writer, sheet_name="Ejercicios Completos", index=False)

            # Hoja 2: Resumen por grupo muscular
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
            resumen_grupos = resumen_grupos.sort_values(
                "Cantidad ejercicios", ascending=False
            )
            resumen_grupos.to_excel(writer, sheet_name="Resumen por Grupo", index=False)

            # Hoja 3: Análisis por dificultad
            por_dificultad = (
                df.groupby(["Dificultad", "Grupo muscular"])
                .size()
                .reset_index(name="Cantidad")
            )
            por_dificultad = por_dificultad.sort_values(
                ["Dificultad", "Cantidad"], ascending=[True, False]
            )
            por_dificultad.to_excel(writer, sheet_name="Por Dificultad", index=False)

            # Hoja 4: Análisis por equipamiento
            por_equipamiento = (
                df.groupby(["Equipamiento", "Grupo muscular"])
                .size()
                .reset_index(name="Cantidad")
            )
            por_equipamiento = por_equipamiento.sort_values("Cantidad", ascending=False)
            por_equipamiento.to_excel(
                writer, sheet_name="Por Equipamiento", index=False
            )

            # Hoja 5: Estadísticas generales
            estadisticas = {
                "Métrica": [
                    "Total de registros",
                    "Ejercicios únicos",
                    "Grupos musculares",
                    "Partes específicas",
                    "Tipos de equipamiento",
                    "Fecha de generación",
                ],
                "Valor": [
                    len(df),
                    df["Ejercicio"].nunique(),
                    df["Grupo muscular"].nunique(),
                    df["Parte específica"].nunique(),
                    df["Equipamiento"].nunique(),
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ],
            }
            df_stats = pd.DataFrame(estadisticas)
            df_stats.to_excel(writer, sheet_name="Estadísticas", index=False)

        print(f"✅ Excel generado: '{nombre_archivo}'")
        return df

    def mostrar_resumen(self, df):
        """Muestra un resumen de los datos generados"""
        print("\n" + "=" * 60)
        print("📊 RESUMEN DE DATOS GENERADOS")
        print("=" * 60)
        print(f"📁 Total de registros: {len(df):,}")
        print(f"🏋️  Ejercicios únicos: {df['Ejercicio'].nunique():,}")
        print(f"💪 Grupos musculares: {df['Grupo muscular'].nunique()}")
        print(f"🎯 Partes específicas: {df['Parte específica'].nunique()}")

        print(f"\n🏆 Top 5 grupos musculares:")
        top_grupos = df["Grupo muscular"].value_counts().head()
        for grupo, cantidad in top_grupos.items():
            print(f"   • {grupo}: {cantidad:,} registros")

        print(f"\n⚡ Distribución por dificultad:")
        dif_stats = df["Dificultad"].value_counts().sort_index()
        for nivel, cantidad in dif_stats.items():
            print(f"   • Nivel {nivel}: {cantidad:,} registros")

        print("\n✅ Proceso completado exitosamente!")


def main():
    """Función principal del programa"""
    scraper = FitcronScraper()

    try:
        # Realizar scraping
        scraper.realizar_scraping()

        # Generar Excel
        df = scraper.generar_excel()

        # Mostrar resumen
        if df is not None:
            scraper.mostrar_resumen(df)

    except Exception as e:
        print(f"❌ Error durante la ejecución: {e}")
        return False

    return True


if __name__ == "__main__":
    success = main()
    if success:
        print(f"\n🎉 ¡Scraping completado con éxito!")
        print(f"📄 Revisa el archivo 'ejercicios_fitcron_completo.xlsx'")
    else:
        print(f"\n❌ El scraping no se completó correctamente")
