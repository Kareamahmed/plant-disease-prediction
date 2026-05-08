from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.resnet50 import preprocess_input
import numpy as np
from src.config import get_config


def image_processor(image_file, target_size=get_config.IMAGE_SIZE):
    # load and resize the image
    img = image.load_img(image_file, target_size=target_size)
    image_array = image.img_to_array(img)
    image_array = np.expand_dims(image_array, axis=0)
    image_array = preprocess_input(image_array)
    return image_array
