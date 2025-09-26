import pandas as pd

# Cargar el Excel generado
print("Cargando el archivo Excel generado...")
excel_file = pd.ExcelFile("ejercicios_fitcron_completo.xlsx")

print(f"Hojas disponibles en el Excel: {excel_file.sheet_names}")

# Leer la hoja principal
df_principal = pd.read_excel(
    "ejercicios_fitcron_completo.xlsx", sheet_name="Ejercicios Completos"
)

print(f"\n--- INFORMACIÓN GENERAL ---")
print(f"Total de filas: {len(df_principal)}")
print(f"Total de columnas: {len(df_principal.columns)}")
print(f"Columnas: {list(df_principal.columns)}")

print(f"\n--- PRIMEROS 5 REGISTROS ---")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", 50)
print(df_principal.head())

print(f"\n--- EJEMPLOS DE EJERCICIOS CON DETALLES ESPECÍFICOS ---")
# Mostrar ejercicios que no sean "General"
ejercicios_especificos = df_principal[
    df_principal["Parte específica"] != "General"
].head(10)
print(
    ejercicios_especificos[
        [
            "Ejercicio",
            "Músculo involucrado",
            "Grupo muscular",
            "Parte específica",
            "Función",
        ]
    ]
)

print(f"\n--- RESUMEN POR GRUPO MUSCULAR ---")
resumen_grupos = pd.read_excel(
    "ejercicios_fitcron_completo.xlsx", sheet_name="Resumen por Grupo"
)
print(resumen_grupos.head(10))

print(f"\n--- ESTADÍSTICAS DE EQUIPAMIENTO ---")
equipamiento_stats = df_principal["Equipamiento"].value_counts().head(10)
print(equipamiento_stats)

print(f"\n--- ESTADÍSTICAS DE DIFICULTAD ---")
dificultad_stats = df_principal["Dificultad"].value_counts()
print(dificultad_stats)

# Guardar también una muestra en CSV para fácil visualización
muestra = df_principal.head(20)
muestra.to_csv("muestra_ejercicios_detallados.csv", index=False, encoding="utf-8-sig")
print(
    f"\nSe ha guardado una muestra de 20 registros en 'muestra_ejercicios_detallados.csv' para fácil visualización."
)
