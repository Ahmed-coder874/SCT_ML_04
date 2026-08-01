import os
import cv2
import numpy as np

from sklearn.model_selection import train_test_split
import tensorflow as tf

to_categorical = tf.keras.utils.to_categorical


DATASET = "leapGestRecog"

images = []
labels = []

gesture_names = {}

label = 0

for person in os.listdir(DATASET):

    person_path = os.path.join(DATASET, person)

    if not os.path.isdir(person_path):
        continue

    for gesture in os.listdir(person_path):

        gesture_path = os.path.join(person_path, gesture)

        gesture_names[label] = gesture

        for image in os.listdir(gesture_path):

            img_path = os.path.join(gesture_path, image)

            img = cv2.imread(img_path)

            img = cv2.resize(img, (64,64))

            images.append(img)

            labels.append(label)

        label += 1

images = np.array(images)

labels = np.array(labels)

print(images.shape)
print(labels.shape)