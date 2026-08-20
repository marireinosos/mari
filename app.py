import streamlit as st
from PIL import Image
import os

st.title("Mi primera App!!")

st.header("En este espacio comienzo a desarrollar mis aplicaciones para interfaces multimodales.")
st.write("Fácilmente puedo realizar backend y frontend.")

# 1. Imagen actualizada (ahora es .png)
image_path = 'lanaDelRey.png'

if os.path.exists(image_path):
    image = Image.open(image_path)
    st.image(image, caption='Interfaces multimodales')
else:
    st.error(f"No se pudo encontrar el archivo: {image_path}")

# 2. La canción de Lana Del Rey reemplazando el texto anterior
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

# Usamos st.text para que respete los saltos de línea de la canción
st.text(cancion)

# 3. Tu input de texto
texto = st.text_input('Escribe algo', 'Este es mi texto')
st.write('Holi bb jajaja', texto)

# 4. Tus dos columnas con todas las interacciones intactas
st.subheader("Ahora usemos 2 columnas")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Esta es la primera columna")
    st.write("Las interfaces multimodales mejoran la experiencia de usuario")
    resp = st.checkbox('Estoy de acuerdo')
    if resp:
        st.write('¡Correcto!')

with col2:
    st.subheader("Esta es la segunda columna")
    modo = st.radio("Que Modalidad es la principal es tu interfaz", ('Visual', 'auditiva', 'Tactil'))
    
    if modo == 'Visual':
        st.write('La vista es fundamental para tu interfaz')
    if modo == 'auditiva':
        st.write('La audición es fundamental para tu interfaz')
    if modo == 'Tactil':
        st.write('El tacto es fundamental para tu interfaz')
