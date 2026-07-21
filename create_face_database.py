import os
import pickle
import cv2
import numpy as np

from app.services.vision.face_recognition import face_recognizer


FACE_FOLDER = "faces"

database = {}


for person in os.listdir(FACE_FOLDER):

    person_folder = os.path.join(FACE_FOLDER, person)

    if not os.path.isdir(person_folder):
        continue

    print(f"\nProcessing: {person}")

    embeddings = []

    for image_name in os.listdir(person_folder):

        image_path = os.path.join(
            person_folder,
            image_name
        )

        image = cv2.imread(image_path)

        if image is None:
            continue

        faces = face_recognizer.detect(image)

        if not faces:
            print(f"No face found: {image_name}")
            continue

        embeddings.append(faces[0]["embedding"])

        print(f"Added: {image_name}")

    if embeddings:

        average_embedding = np.mean(
            embeddings,
            axis=0
        )

        database[person] = average_embedding

        print(f"Saved {len(embeddings)} images for {person}")


with open(
    "face_database.pkl",
    "wb"
) as file:

    pickle.dump(database, file)


print("\nDatabase created successfully!")
print(database.keys())