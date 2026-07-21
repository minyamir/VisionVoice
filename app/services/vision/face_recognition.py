from insightface.app import FaceAnalysis

from app.services.vision.face_database import face_database



class FaceRecognizer:
    """
    Face Detection + Recognition

    Features:
    - Detect faces
    - Extract embeddings
    - Identify known people
    """


    def __init__(self):

        self.model = FaceAnalysis(
            name="buffalo_l"
        )


        self.model.prepare(
            ctx_id=0,
            det_size=(640,640)
        )



    def detect(self, frame):


        faces = self.model.get(frame)


        results = []


        for face in faces:


            bbox = face.bbox.astype(int)


            # Get embedding
            embedding = face.embedding


            # Compare with database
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



face_recognizer = FaceRecognizer()