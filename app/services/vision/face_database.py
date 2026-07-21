import pickle
import os
import numpy as np


class FaceDatabase:
    """
    Stores and recognizes known people.
    """

    def __init__(self, database_path="face_database.pkl"):

        self.database_path = database_path
        self.faces = {}

        self.load()

    def load(self):

        if os.path.exists(self.database_path):

            with open(self.database_path, "rb") as file:
                self.faces = pickle.load(file)

            print("Face database loaded")

        else:
            print("No face database found")

    def compare(
        self,
        embedding,
        threshold=20
    ):
        """
        Compare new face with database.
        """

        if not self.faces:
            return "Unknown"

        best_match = "Unknown"
        best_distance = float("inf")

        for name, known_embedding in self.faces.items():

            distance = np.linalg.norm(
                embedding - known_embedding
            )

            print(f"{name}: {distance:.4f}")

            if distance < best_distance:
                best_distance = distance
                best_match = name

        print(f"Best Match: {best_match}")
        print(f"Best Distance: {best_distance:.4f}")

        if best_distance < threshold:
            return best_match

        return "Unknown"


face_database = FaceDatabase()