from insightface.app import FaceAnalysis

from app.services.vision.face_database import face_database


class FaceRecognizer:

    def __init__(self):
        # Do NOT load the model when the server starts
        self.model = None

    def _load_model(self):

        # Load the model only when face recognition is needed
        if self.model is None:

            print("Loading InsightFace model...")

            self.model = FaceAnalysis(
                name="buffalo_l",
                providers=["CPUExecutionProvider"]
            )

            self.model.prepare(
                ctx_id=-1,
                det_size=(640, 640)
            )

            print("InsightFace model loaded successfully.")

        return self.model

    def detect(self, frame):

        # Load model only now
        model = self._load_model()

        faces = model.get(frame)

        results = []

        for face in faces:

            bbox = face.bbox.astype(int)

            embedding = face.embedding

            name = face_database.compare(
                embedding
            )

            results.append(
                {
                    "bbox": [
                        int(bbox[0]),
                        int(bbox[1]),
                        int(bbox[2]),
                        int(bbox[3])
                    ],

                    "confidence": float(
                        face.det_score
                    ),

                    "name": name,

                    "embedding": embedding
                }
            )

        return results


# Create the object WITHOUT loading the model
face_recognizer = FaceRecognizer()
