import streamlit as st
import cv2
import pytesseract
from PIL import Image, ImageOps
import numpy as np
import qrcode
import re

st.title("QR स्कैनर")

uploaded_file = st.file_uploader("बैच की फोटो चुनें...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    image = ImageOps.exif_transpose(image)
    
    gray = cv2.cvtColor(np.asarray(image), cv2.COLOR_RGB2GRAY)
    text = pytesseract.image_to_string(gray)
    
    # बैच नंबर फ़िल्टर
    match = re.search(r'[A-Za-z0-9-]+', text)
    batch_no = match.group(0) if match else text

    st.image(image, caption='अपलोड की गई फोटो', use_column_width=True)
    st.write("पहचाना गया बैच नंबर:", batch_no)
    
    qr = qrcode.QRCode()
    qr.add_data(batch_no)
    qr.make(fit=True)
    img = qr.make_image()
    img.save('batch_qr.png')
    
    st.image('batch_qr.png', caption='तैयार QR कोड')
