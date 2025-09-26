# 🏋️ Scraper de Ejercicios FitCron

Este proyecto realiza un scraping completo de la página [FitCron](https://fitcron.com/exercises) para extraer información detallada sobre ejercicios de fitness, incluyendo qué parte específica de cada músculo trabaja cada ejercicio.

## 📋 Características

- **Scraping completo** de todos los ejercicios disponibles en FitCron
- **Información detallada** de músculos y sus partes específicas
- **Excel con múltiples hojas** para diferentes análisis
- **Modo headless** (sin ventana del navegador)
- **Manejo de errores** robusto
- **Progreso en tiempo real** durante la ejecución

## 📊 Datos Extraídos

Para cada ejercicio se obtiene:

- **Información básica**: Nombre, tipo, dificultad, equipamiento
- **Músculos**: Principal e involucrados
- **Detalles específicos**: Qué parte exacta del músculo se trabaja
- **Función**: Descripción de la función de cada parte muscular
- **Media**: URL del GIF/imagen demostrativa

## 📁 Archivos del Proyecto

- `scraper_final.py` - Script principal optimizado
- `musculos.json` - Base de datos de músculos y sus partes
- `scrap_completo.py` - Versión anterior del scraper
- `tipomus.py` - Script para identificar tipos de músculos
- `scrap.py` - Script original básico

## 🚀 Instalación y Uso

### 1. Instalar Dependencias

```bash
pip install selenium webdriver-manager pandas openpyxl
```

### 2. Ejecutar el Scraper

```bash
python scraper_final.py
```

### 3. Resultados

El script generará un archivo `ejercicios_fitcron_completo.xlsx` con las siguientes hojas:

- **Ejercicios Completos**: Todos los datos detallados
- **Resumen por Grupo**: Estadísticas por grupo muscular
- **Por Dificultad**: Análisis por nivel de dificultad
- **Por Equipamiento**: Análisis por tipo de equipamiento
- **Estadísticas**: Métricas generales del dataset

## 📈 Ejemplo de Datos Generados

| Ejercicio      | Músculo involucrado | Grupo muscular | Parte específica | Función                                        |
| -------------- | ------------------- | -------------- | ---------------- | ---------------------------------------------- |
| Press de banca | Pectoral mayor      | Pecho          | Esternal (medio) | parte media del pecho, press plano             |
| Curl de bíceps | Bíceps braquial     | Bíceps         | Cabeza larga     | más externo, define la parte externa del brazo |

## 🎯 Características Técnicas

- **Navegador**: Chrome en modo headless
- **Tiempo estimado**: 3-5 minutos para ~750 ejercicios
- **Registros generados**: ~4,300 (considerando múltiples músculos por ejercicio)
- **Formato de salida**: Excel (.xlsx) y CSV de muestra

## ⚙️ Configuración de Músculos

El archivo `musculos.json` contiene la estructura detallada de músculos:

```json
{
  "Pecho": {
    "Pectoral mayor": {
      "Clavicular (superior)": "parte superior del pecho, se activa en press inclinado",
      "Esternal (medio)": "parte media del pecho, press plano",
      "Abdominal (inferior)": "parte inferior, press declinado o fondos"
    }
  }
}
```

## 📊 Estadísticas Típicas

- **Total de ejercicios**: ~750
- **Registros totales**: ~4,300
- **Grupos musculares**: 11
- **Partes específicas**: 39
- **Tipos de equipamiento**: +20

## 🛠️ Personalización

Puedes modificar:

- **musculos.json**: Agregar más músculos o detalles
- **Configuración del navegador**: En la clase `FitcronScraper`
- **Hojas del Excel**: En el método `generar_excel()`
- **Filtros de datos**: En el método `procesar_ejercicio()`

## 🔧 Solución de Problemas

### Error de ChromeDriver

```
WebDriverException: 'chromedriver' executable needs to be in PATH
```

**Solución**: El script usa `webdriver-manager` que descarga automáticamente ChromeDriver.

### Error de módulos

```
ModuleNotFoundError: No module named 'selenium'
```

**Solución**: Instalar dependencias con `pip install -r requirements.txt`

### Página no carga

**Solución**: Verificar conexión a internet y que FitCron esté disponible.

## 📝 Notas Importantes

- El scraping respeta la estructura de la página web
- Se ejecuta en modo headless para mejor rendimiento
- Los datos se procesan en memoria para optimizar velocidad
- Compatible con Windows, macOS y Linux

## 🤝 Contribuciones

Para mejorar el proyecto:

1. Ampliar la base de datos de músculos en `musculos.json`
2. Añadir más análisis en las hojas del Excel
3. Implementar filtros adicionales
4. Mejorar el manejo de errores

## ⚖️ Consideraciones Legales

Este scraper es para uso educativo y personal. Respeta los términos de servicio de FitCron y usa los datos de manera responsable.

---

**Desarrollado con ❤️ para la comunidad fitness**
