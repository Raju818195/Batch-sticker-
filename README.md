# Batch-sticker-{
  "name": "Python 3",
  // Or use a Dockerfile or Docker Compose file. More info: https://containers.dev/guide/dockerfile
  "image": "mcr.microsoft.com/devcontainers/python:1-3.11-bookworm",
  "customizations": {
    "codespaces": {
      "openFiles": [
        "README.md",
        "App.py"
      ]
    },
    "vscode": {
      "settings": {},
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance"
      ]
    }
  },
  "updateContentCommand": "[ -f packages.txt ] && sudo apt update && sudo apt upgrade -y && sudo xargs apt install -y <packages.txt; [ -f requirements.txt ] && pip3 install --user -r requirements.txt; pip3 install --user streamlit; echo '✅ Packages installed and Requirements met'",
  "postAttachCommand": {
    "server": "streamlit run App.py --server.enableCORS false --server.enableXsrfProtection false"
  },
  "portsAttributes": {
    "8501": {
      "label": "Application",
      "onAutoForward": "openPreview"
    }
  },
  "forwardPorts": [
    8501
  ]
py‎
+33
Lines changed: 33 additions & 0 deletions
Original file line number	Diff line number	Diff line change
@@ -0,0 +1,33 @@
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
streamlit
opencv-python,
pytesseract,
Pillow,
numpy, qr code
