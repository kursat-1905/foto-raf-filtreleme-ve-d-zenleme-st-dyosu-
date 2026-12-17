import streamlit as st
import cv2
import numpy as np
from PIL import Image
from io import BytesIO

st.set_page_config(page_title="Fotoğraf Filtre ve Düzenleme Stüdyosu", page_icon="📷", layout="wide")
st.title("📷 Fotoğraf Filtre ve Düzenleme Stüdyosu")
st.write("OpenCV ile temel fotoğraf düzenleme ve filtreleme uygulaması.")

uploaded = st.file_uploader("Düzenlemek için bir fotoğraf yükleyin", type=["jpg", "jpeg", "png"])

if uploaded:
    pil_img = Image.open(uploaded).convert("RGB")
    original = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

    st.sidebar.header("Düzenleme Ayarları")
    brightness = st.sidebar.slider("Parlaklık", -100, 100, 0)
    contrast = st.sidebar.slider("Kontrast", 0.5, 2.0, 1.0, 0.1)
    filter_name = st.sidebar.selectbox("Filtre", ["Yok", "Gri Tonlama", "Gauss Bulanıklaştırma", "Medyan Filtre", "Kenar Bulma (Canny)", "Keskinleştirme"])
    rotate = st.sidebar.selectbox("Döndürme", ["0°", "90°", "180°", "270°"])

    processed = cv2.convertScaleAbs(original, alpha=contrast, beta=brightness)

    if filter_name == "Gri Tonlama":
        processed = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
        processed = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
    elif filter_name == "Gauss Bulanıklaştırma":
        processed = cv2.GaussianBlur(processed, (5, 5), 0)
    elif filter_name == "Medyan Filtre":
        processed = cv2.medianBlur(processed, 5)
    elif filter_name == "Kenar Bulma (Canny)":
        gray = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 75, 150)
        processed = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    elif filter_name == "Keskinleştirme":
        kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
        processed = cv2.filter2D(processed, -1, kernel)

    if rotate == "90°":
        processed = cv2.rotate(processed, cv2.ROTATE_90_CLOCKWISE)
    elif rotate == "180°":
        processed = cv2.rotate(processed, cv2.ROTATE_180)
    elif rotate == "270°":
        processed = cv2.rotate(processed, cv2.ROTATE_90_COUNTERCLOCKWISE)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Orijinal Fotoğraf")
        st.image(cv2.cvtColor(original, cv2.COLOR_BGR2RGB), use_container_width=True)
    with col2:
        st.subheader("Düzenlenmiş Fotoğraf")
        st.image(cv2.cvtColor(processed, cv2.COLOR_BGR2RGB), use_container_width=True)

    ok, encoded = cv2.imencode(".png", processed)
    if ok:
        st.download_button("Düzenlenmiş Fotoğrafı İndir", encoded.tobytes(), "duzenlenmis_fotograf.png", "image/png")
else:
    st.info("Başlamak için sol üstteki alandan JPG veya PNG fotoğraf yükleyin.")
