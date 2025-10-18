import streamlit as st

# 🌱 Título y descripción del asistente
st.title("🤖 Asistente Ambiental del Perú 🇵🇪")
st.write("""
Este asistente está basado en la **Ley General del Ambiente (Ley N° 28611)** y otras normas ambientales vigentes.
Su propósito es **orientar al ciudadano sobre temas ecológicos, sostenibilidad y derechos ambientales**.

⚠️ *Nota: No constituye asesoría legal profesional.*
""")

# 🧠 Simulación simple de respuesta
pregunta = st.text_input("Haz tu pregunta ambiental:")
if pregunta:
    st.success("Respuesta generada: Según la Ley N° 28611, todos los ciudadanos tienen derecho a un ambiente equilibrado y adecuado para el desarrollo de su vida.")
    st.info("💡 Fuente: Constitución Política del Perú, Art. 2, inciso 22; Ley General del Ambiente, Art. I del Título Preliminar.")
