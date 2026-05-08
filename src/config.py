import os


class Appconfig:

    BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    MODEL_PATH = os.path.join(
        BASE_DIR, "trained_model", "plant-disease-prediction.keras"
    )
    CLASSES_PATH = os.path.join(BASE_DIR, "classes.json")

    IMAGE_SIZE = (224,224)
    PAGE_TITLE = "Plant Disease Prediction"
    PAGE_ICON = "🌿"

get_config = Appconfig()



