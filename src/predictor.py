from src.config import get_config
import tensorflow as tf
import json
from src.image_processor import image_processor
import numpy as np



class Predictor:
    def __init__(self):
        self.model = tf.keras.models.load_model(get_config.MODEL_PATH)
        with open(get_config.CLASSES_PATH , 'r') as f:
            self.classes = json.load(f)


    def predict(self,image_file):
        processed_image = image_processor(image_file=image_file)

            # make prediction
        predictions = self.model.predict(processed_image)
        predicted_class_index = np.argmax(predictions[0])
        predicted_class_label = self.classes[str(predicted_class_index)]
        confidence = np.max(predictions[0]) * 100
        return predicted_class_label, confidence
        
