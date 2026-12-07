import keras
from keras import layers
import tensorflow as tf
import numpy as np

def build_modern_lenet():
    inputs = layers.Input(shape=(32, 32, 1))
    x = layers.Conv2D(filters=6, kernel_size=5, strides=1, padding="valid", activation="relu")(inputs)
    x = layers.MaxPooling2D(2, strides=2)(x)
    x = layers.Conv2D(filters=16, kernel_size=5, strides=1, padding="valid", activation="relu")(x)
    x = layers.MaxPooling2D(2, strides=2)(x)
    x = layers.Conv2D(filters=120, kernel_size=5, strides=1, padding="valid", activation="relu")(x)
    x = layers.Flatten()(x)
    x = layers.Dense(84, activation="relu")(x)
    outputs = layers.Dense(10)(x)

    model = keras.Model(inputs=inputs, outputs=outputs)
    return model