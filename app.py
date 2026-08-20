import streamlit as st
import os
import time
import glob
from gtts import gTTS
from PIL import Image
import base64

st.title("Conversión de Texto a Audio de Mari Reinoso")

# Cargamos la imagen correcta
image = Image.open('lanaDelRey.jpg')
st.image(image, width=350)

with st.sidebar:
    st.subheader("Escribe y/o selecciona texto para ser escuchado.")

# Crea la carpeta temporal si no existe
try:
    os.mkdir("temp")
except:
    pass

st.subheader("Una pequeña Canción de Lana Del Rey.")

# La letra completa de la canción guardada en una variable
cancion = """This is a simple song, gonna write it for a friend
My shirt is inside out, I'm messy with the pen
He met Margaret on a rooftop, she was wearing white
And he was like: I might be in trouble
He had flashes of the good life, he was like
Shall I jump off this building now or do it on the double?
'Cause, baby, if your love is in trouble
Baby, if your love is in trouble
Baby, if your love is in trouble
When you know, you know
When you know, you know
It kinda makes me laugh
Running down that path
When you're good, it's gold
'Cause when you know, you know
A word to all my friends
With their red fires, their white ice
Their black eyes and their blue lies
If you're asking yourself: How do you know?
Then that's your answer, the answer is no
You gotta run, gotta run, run, run, run like your head's on fire
Run away like your head is on fire
'Cause, baby, if your love is in trouble
Baby, if your love is in trouble
Baby, if your love is in trouble
When you know, you know
When you know, you know
It kinda makes me laugh
Running down that path
When you're good as gold
'Cause when you know, you know
When you're old, you're old
Like Hollywood and me
The diamond on your ring
The soul that you bring to the table
The one that makes me sing, 'ing in a minor key
'Cause when you know, you know
When you know, you know
So if you don't know
Don't give up
'Cause you never know what the new day might bring
Maybe tomorrow you'll know
Maybe tomorrow you'll know
Maybe tomorrow you'll know
I mean, join the party
By the way, the party is December 18 (hey, let's waltz this out, 'cause)
'Cause when you know, you know
When you're old, you're old
Like Hollywood and me
That diamond on your ring
The soul that you bring to the table
The one that makes me sing, 'ing in a minor key
Diamond on your ring
'Cause when you know, you know
When you know, you know"""

# Mostramos la letra respetando los saltos de línea
st.text(cancion)
            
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
        # Reemplazamos los espacios por guiones bajos para no romper el archivo
        my_file_name = text[0:20].replace(" ", "_")
    except:
        my_file_name = "audio"
    
    tts.save(f"temp/{my_file_name}.mp3")
    return my_file_name, text

if st.button("convertir a Audio"):
    # Pequeña validación para evitar que el programa falle si se le da click sin texto
    if text.strip() != "":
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
    else:
        st.warning("Por favor, ingresa o pega algún texto antes de convertir a audio.")

def remove_files(n):
    mp3_files = glob.glob("temp/*mp3")
    if len(mp3_files) != 0:
        now = time.time()
        n_days = n * 86400
        for f in mp3_files:
            if os.stat(f).st_mtime < now - n_days:
                os.remove(f)
                print("Deleted ", f)

# Sin comillas extra, código limpio
remove_files(7)
