import streamlit as st
from pypdf import PdfReader
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Cargar variables de entorno (API Key)
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

@st.cache_resource
def configurar_gemini():
   
    return genai.GenerativeModel("models/gemini-2.5-flash")

ia_correctora = configurar_gemini()

#---- LÓGICA DESCIFRADO --
def descifrar_cesar(texto, desplazamiento):
    resultado = ""
    for letra in texto:
        if letra.isalpha():
            base = ord('A') if letra.isupper() else ord('a')
            # Formula: (x - n) % 26
            pos = (ord(letra) - base - desplazamiento) % 26
            resultado += chr(pos + base)
        else:
            resultado += letra
    return resultado

st.set_page_config(page_title="Decodificador César con IA", page_icon="🔐")
st.title("🔐 Decodificador César + Google Gemini")

archivo_subido = st.file_uploader("Sube tu archivo PDF cifrado", type="pdf")

if archivo_subido:
    # 1. Extraer texto
    lector = PdfReader(archivo_subido)
    texto_cifrado = "".join([pagina.extract_text() or "" for pagina in lector.pages])

    if texto_cifrado.strip():
        st.info("✅ Texto extraído correctamente")
        with st.expander("Ver texto original (Cifrado)"):
            st.text_area("Vista previa", texto_cifrado, height=150)

        # BOTÓN DE ACCIÓN
        if st.button("Descifrar y Corregir con IA"):
            with st.spinner("Descifrando matemáticamente y consultando a Gemini..."):
                # Paso 1: Descifrado César
                texto_matematico = descifrar_cesar(texto_cifrado, 4)
                
                # Paso 2: Corrección con Gemini
                # Le enviamos un fragmento para que entienda el contexto
                prompt = f"""
                He descifrado un texto usando César, pero puede tener errores. 
                Por favor, corrígelo para que sea un español fluido y natural. 
                Solo devuelve el texto corregido:
                
                {texto_matematico[:2000]} 
                """
                
                try:
                    respuesta = ia_correctora.generate_content(prompt)
                    texto_final = respuesta.text
                    
                    st.success("✨ ¡Proceso completado!")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("1. Descifrado César")
                        st.write(texto_matematico)
                    
                    with col2:
                        st.subheader("2. Corregido por Gemini")
                        st.write(texto_final)
                        
                except Exception as e:
                    st.error(f"Error con Gemini: {e}")
    else:
        st.warning("El PDF parece estar vacío o contiene solo imágenes.")