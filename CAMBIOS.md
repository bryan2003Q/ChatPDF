# Documentación de Cambios: Soporte Multi-formato en ChatPDF

Este documento detalla todas las modificaciones realizadas al archivo `app.py` para extender su capacidad de procesar no solo archivos PDF, sino también documentos de Word, Excel, CSV, Texto plano y PowerPoint.

## Paso 1: Inclusión de nuevas librerías
Se agregaron las importaciones necesarias para manejar los diferentes formatos de archivos:
- `pandas`: Para el procesamiento de datos en archivos Excel (.xlsx) y CSV.
- `docx`: Para la extracción de texto en documentos de Microsoft Word.
- `pptx`: Para la lectura de presentaciones de PowerPoint.

```python
import pandas as pd
import docx
from pptx import Presentation
```

## Paso 2: Generalización de la función de Hash
Se cambió el nombre de la función `hash_pdf` a `hash_file`.
- **Por qué**: La función ahora genera un identificador único para cualquier tipo de archivo subido, no solo para PDFs. Esto ayuda a la aplicación a saber si el archivo ha cambiado para resetear la base de datos vectorial de ser necesario.

## Paso 3: Implementación de nuevos Extractores
Se crearon funciones específicas para extraer texto de cada formato, asegurando que el resultado siempre sea una cadena de texto limpia:

1.  **Word (.docx)**: Extrae el texto de todos los párrafos del documento.
2.  **Texto plano (.txt)**: Lee el contenido directamente y lo decodifica a UTF-8.
3.  **CSV**: Utiliza Pandas para leer los datos y los convierte a una representación de texto tabular.
4.  **Excel (.xlsx)**: Recorre todas las pestañas (hojas) del archivo y convierte las tablas en texto.
5.  **PowerPoint (.pptx)**: Recorre cada diapositiva y extrae el texto de todos los cuadros de texto encontrados.

## Paso 4: Creación de la Función Orquestadora
Se implementó la función `extract_text_by_file_type(uploaded_file)`.
- **Función**: Actúa como un "controlador". Detecta la extensión del archivo subido por el usuario y llama automáticamente al extractor correspondiente. Si el formato no es reconocido, devuelve una cadena vacía.

## Paso 5: Actualización de la Interfaz de Usuario (Streamlit)
Se realizaron ajustes visuales y lógicos en la interfaz:
- **Título**: Se actualizó para reflejar que ahora soporta "PDF y otros documentos".
- **Cargador de archivos**: Se modificó `st.file_uploader` para que el navegador permita seleccionar archivos con las extensiones `pdf`, `docx`, `xlsx`, `csv`, `txt` y `pptx`.
- **Mensajes de estado**: Se cambiaron textos como "Procesando PDF..." por "Procesando archivo..." para mantener la coherencia con la nueva funcionalidad multi-formato.

## Paso 6: Integración en el flujo RAG
A pesar de los cambios anteriores, el flujo de **IA (RAG)** permanece intacto:
- El texto extraído (venga de donde venga) se divide en fragmentos (chunks).
- Los fragmentos se guardan en **ChromaDB**.
- **Gemini** utiliza esos fragmentos para responder con precisión.

---
**Nota**: Para que estos cambios funcionen, es obligatorio ejecutar `pip install -r requirements.txt` para instalar las nuevas dependencias.
