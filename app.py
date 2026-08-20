import streamlit as st
import os
import time
import glob
from gtts import gTTS
from PIL import Image
import base64

st.title("Conversión de Texto a Audio de Mari Reinoso")

# Cambiamos la imagen por la que solicitaste
image = Image.open('lanaDelRey.jpg')
st.image(image, width=350)

with st.sidebar:
    st.subheader("Escribe y/o selecciona texto para ser escuchado.")

try:
    os.mkdir("temp")
except:
    pass

st.subheader("Una pequeña Canción de Lana Del Rey.")

# Aquí ponemos el fragmento de la canción y el resumen. 
# Puedes buscar la letra completa en Google y reemplazar este texto si lo deseas.
cancion = """This is a simple song, gonna write it for a friend
My shirt is inside out, I'm messy with the pen
He met Margaret on a rooftop, she was wearing white
And he was like: I might be in trouble...

(Esta canción cuenta la historia de cómo se conocieron dos amigos de Lana, hablando sobre la magia de saber cuándo encuentras al amor de tu vida. Puedes buscar la letra completa en Google para escucharla entera)."""

st.write(cancion)
            
st.markdown("¿Quieres escucharlo? Copia el texto")
text = st.text_area("Ingrese El texto a escuchar.")

tld = 'com'
option_lang = st.selectbox(
    "Selecciona el lenguaje",
    ("Español", "English")
)

if option_lang == "Español":
    lg = 'es'
if option_lang == "English":
    lg = 'en'

def text_to_speech(text, tld, lg):
    tts = gTTS(text, lang=lg)
    try:
        # Se agrega un replace para evitar que los espacios rompan el nombre del archivo
        my_file_name = text[0:20].replace(" ", "_")
    except:
        my_file_name = "audio"
    
    tts.save(f"temp/{my_file_name}.mp3")
    return my_file_name, text

if st.button("convertir a Audio"):
    result, output_text = text_to_speech(text, 'com', lg)
    audio_file = open(f"temp/{result}.mp3", "rb")
    audio_bytes = audio_file.read()
    
    st.markdown("## Tú audio:")
    st.audio(audio_bytes, format="audio/mp3", start_time=0)

    with open(f"temp/{result}.mp3", "rb") as f:
        data = f.read()

    def get_binary_file_downloader_html(bin_file, file_label='File'):
        bin_str = base64.b64encode(data).decode()
        href = f'<a href="data:application/octet-stream;base64,{bin_str}" download="{os.path.basename(bin_file)}">Download {file_label}</a>'
        return href
        
    st.markdown(get_binary_file_downloader_html(f"temp/{result}.mp3", file_label="Audio File"), unsafe_allow_html=True)

def remove_files(n):
    mp3_files = glob.glob("temp/*mp3")
    if len(mp3_files) != 0:
        now = time.time()
        n_days = n * 86400
        for f in mp3_files:
            if os.stat(f).st_mtime < now - n_days:
                os.remove(f)
                print("Deleted ", f)

remove_files(7)')
