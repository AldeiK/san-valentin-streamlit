import streamlit as st
import random

st.set_page_config(
    page_title="¿Quieres ser mi San Valentín?",
    page_icon="💜",
    layout="centered"
)

# ===================== ESTILOS =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Montserrat:wght@300&display=swap');

body {
    background: radial-gradient(circle at top, #1a1f4a, #050714);
    overflow: hidden;
}

/* ESTRELLAS */
.star {
    position: fixed;
    width: 2px;
    height: 2px;
    background: white;
    border-radius: 50%;
    animation: twinkle 3s infinite ease-in-out;
    opacity: 0.8;
}

@keyframes twinkle {
    0% { opacity: 0.2; }
    50% { opacity: 1; }
    100% { opacity: 0.2; }
}

/* FLORES */
.flower {
    position: fixed;
    width: 42px;
    height: 42px;
    animation: float 16s linear infinite;
}

.petal {
    position: absolute;
    width: 22px;
    height: 22px;
    background: radial-gradient(circle, #ffffff, #e6e6ff);
    border-radius: 50% 50% 50% 0;
    transform-origin: bottom right;
}

.petal:nth-child(1) { transform: rotate(0deg) translate(12px); }
.petal:nth-child(2) { transform: rotate(72deg) translate(12px); }
.petal:nth-child(3) { transform: rotate(144deg) translate(12px); }
.petal:nth-child(4) { transform: rotate(216deg) translate(12px); }
.petal:nth-child(5) { transform: rotate(288deg) translate(12px); }

.center {
    position: absolute;
    width: 10px;
    height: 10px;
    background: #f5f5ff;
    border-radius: 50%;
    top: 16px;
    left: 16px;
}

@keyframes float {
    0% { transform: translateY(120vh) rotate(0deg); opacity: 0; }
    10% { opacity: 1; }
    100% { transform: translateY(-140vh) rotate(360deg); opacity: 0; }
}

/* TEXTO */
.title {
    font-family: 'Playfair Display', serif;
    font-size: 52px;
    color: white;
    text-align: center;
    margin-top: 90px;
}

.subtitle {
    font-family: 'Montserrat', sans-serif;
    font-size: 28px;
    color: #e6e6ff;
    text-align: center;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #b8b8ff;
    margin-top: 60px;
    font-size: 16px;
}

/* BOTÓN */
button[kind="primary"] {
    background: linear-gradient(135deg, #cfa7ff, #8f6bff);
    color: white;
    font-size: 22px;
    font-family: 'Montserrat', sans-serif;
    padding: 14px 42px;
    border-radius: 50px;
    border: none;
    box-shadow: 0 0 18px rgba(180, 140, 255, 0.7);
    transition: all 0.4s ease;
    animation: pulse 2.5s infinite;
}

button[kind="primary"]:hover {
    transform: scale(1.08);
    box-shadow: 0 0 35px rgba(210, 180, 255, 1);
}

@keyframes pulse {
    0% { box-shadow: 0 0 18px rgba(180, 140, 255, 0.6); }
    50% { box-shadow: 0 0 35px rgba(210, 180, 255, 1); }
    100% { box-shadow: 0 0 18px rgba(180, 140, 255, 0.6); }
}

/* CORAZONES */
.heart {
    position: fixed;
    bottom: -40px;
    font-size: 30px;
    animation: rise 6s ease-in forwards;
}

@keyframes rise {
    0% { transform: translateY(0) scale(1); opacity: 1; }
    100% { transform: translateY(-130vh) scale(1.6); opacity: 0; }
}
</style>
""", unsafe_allow_html=True)

# ===================== ESTRELLAS =====================
for i in range(80):
    st.markdown(
        f"<div class='star' style='top:{(i*1.3)%100}%; left:{(i*7)%100}%; animation-delay:{i*0.1}s;'></div>",
        unsafe_allow_html=True
    )

# ===================== FLORES =====================
for i in range(12):
    st.markdown(f"""
    <div class="flower" style="left:{i*8}%; animation-delay:{i*1.6}s;">
        <div class="petal"></div>
        <div class="petal"></div>
        <div class="petal"></div>
        <div class="petal"></div>
        <div class="petal"></div>
        <div class="center"></div>
    </div>
    """, unsafe_allow_html=True)

# ===================== TEXTO =====================
st.markdown("<div class='title'>Bajo este cielo estrellado ✨</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>¿Quieres ser mi San Valentín? 💜</div>", unsafe_allow_html=True)

st.write("")

# ===================== BOTÓN (CENTRADO REAL) =====================
col1, col2, col3 = st.columns([2, 2, 2])
with col2:
    clicked = st.button("💖 Sí, quiero 💖", type="primary")

# ===================== CORAZONES =====================
if clicked:
    for i in range(25):
        st.markdown(
            f"<div class='heart' style='left:{random.randint(5,95)}%; animation-delay:{i*0.12}s;'>💜</div>",
            unsafe_allow_html=True
        )
    st.markdown(
        "<div class='subtitle'>Entonces esta historia acaba de comenzar 🌙✨</div>",
        unsafe_allow_html=True
    )

st.markdown("<div class='footer'>Hecho con todo mi cariño 🤍</div>", unsafe_allow_html=True)
