import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(page_title="DIP Project", layout="wide")

st.title("Digital Image Processing System")
st.write("Upload an image and perform different image processing operations.")

uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    img = np.array(image)

    st.subheader("Original Image")
    st.image(img, width=400)

    operation = st.selectbox(
        "Select Operation",
        [
            "Negative",
            "Flip",
            "Rotation",
            "Scaling",
            "Shrinking",
            "Thresholding",
            "Translation",
            "Zooming"
        ]
    )

    result = None

    if operation == "Negative":
        result = 255 - img

    elif operation == "Flip":
        direction = st.selectbox(
            "Flip Direction",
            ["Horizontal", "Vertical", "Both"]
        )
        code = {"Horizontal": 1, "Vertical": 0, "Both": -1}
        result = cv2.flip(img, code[direction])

    elif operation == "Rotation":
        angle = st.slider("Rotation Angle", 0, 360, 90)
        h, w = img.shape[:2]
        matrix = cv2.getRotationMatrix2D(
            (w // 2, h // 2), angle, 1
        )
        result = cv2.warpAffine(img, matrix, (w, h))

    elif operation == "Scaling":
        scale = st.slider("Scale Factor", 0.5, 3.0, 1.5)
        h, w = img.shape[:2]
        result = cv2.resize(
            img, (int(w * scale), int(h * scale))
        )

    elif operation == "Shrinking":
        scale = st.slider("Shrink Factor", 0.1, 0.9, 0.5)
        h, w = img.shape[:2]
        result = cv2.resize(
            img, (max(1, int(w * scale)), max(1, int(h * scale)))
        )

    elif operation == "Thresholding":
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        threshold = st.slider("Threshold Value", 0, 255, 127)
        _, result = cv2.threshold(
            gray, threshold, 255, cv2.THRESH_BINARY
        )

    elif operation == "Translation":
        tx = st.slider("Move X", -200, 200, 50)
        ty = st.slider("Move Y", -200, 200, 50)
        h, w = img.shape[:2]
        matrix = np.float32([[1, 0, tx], [0, 1, ty]])
        result = cv2.warpAffine(img, matrix, (w, h))

    elif operation == "Zooming":
        zoom = st.slider("Zoom Factor", 1.0, 3.0, 2.0)
        h, w = img.shape[:2]
        resized = cv2.resize(
            img, (int(w * zoom), int(h * zoom))
        )
        rh, rw = resized.shape[:2]
        x = (rw - w) // 2
        y = (rh - h) // 2
        result = resized[y:y+h, x:x+w]

    st.subheader("Processed Image")
    st.image(result, width=400)

    output = Image.fromarray(result)
    import io
    buffer = io.BytesIO()
    output.save(buffer, format="PNG")

    st.download_button(
        "Download Processed Image",
        data=buffer.getvalue(),
        file_name="processed_image.png",
        mime="image/png"
    )