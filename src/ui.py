import streamlit as st
from PIL import Image
from src.config import get_config

class PlantDiseaseUI:
    def __init__(self, predictor):
        self.predictor = predictor

    def setup_page(self):
        st.set_page_config(
            page_title=get_config.PAGE_TITLE,
            page_icon=get_config.PAGE_ICON,
            layout="wide"
        )

    def render_sidebar(self):
        st.sidebar.header("About")
        st.sidebar.write("""
        This app predicts plant diseases from leaf images using a **ResNet-based deep learning model**.

        ### Tips for better results:
        - Upload a **clear leaf image**
        - Keep the leaf centered
        - Avoid very blurry images
        - Use images similar to PlantVillage style
        """)

    def render_header(self):
        st.title("🌿 Plant Disease Prediction")

    def render_main(self):
        uploaded_image = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

        if uploaded_image is not None:
            img = Image.open(uploaded_image)

            col1, col2 = st.columns([1, 1])

            with col1:
                st.image(img, caption="Uploaded Image", width="stretch")

            with col2:
                st.markdown("### Prediction Panel")
                st.write("Click the button below to analyze the uploaded image.")

                if st.button("🔍 Predict", width="stretch"):
                    with st.spinner("Analyzing image..."):
                        predicted_class, confidence = self.predictor.predict(uploaded_image)

                    st.success(f"Prediction: **{predicted_class}**")
                    st.write(f"Confidence: {confidence:.2f}%")
                    st.progress(min(int(confidence), 100))

    def run(self):
        self.setup_page()
        self.render_sidebar()
        self.render_header()
        self.render_main()