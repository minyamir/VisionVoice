from fastapi import APIRouter, HTTPException, UploadFile, File
import cv2
import numpy as np

from app.services.vision.camera import camera_service
from app.services.vision.object_detection import object_detector
from app.services.vision.scene_description import scene_analyzer
from app.services.vision.obstacle_detection import navigator
from app.services.vision.face_recognition import face_recognizer
from app.services.vision.object_priority import object_priority
from app.services.vision.wall_detection import wall_detector
from app.services.vision.pole_detection import pole_detector

router = APIRouter(
    prefix="/vision",
    tags=["Vision"]
)


# ==========================================================
# OBJECT DETECTION
# ==========================================================
@router.get("/detect")
def detect_objects():

    try:

        print("VISION API: Opening camera...")

        camera_service.open()

        print("VISION API: Warming up camera...")

        # Capture several frames to stabilize camera
        frame = None

        for i in range(5):

            frame = camera_service.get_frame()

            print(
                f"VISION API: Warm-up frame {i + 1}/5"
            )

        print("VISION API: Running YOLO...")

        results = object_detector.detect(
            frame
        )

        print(
            f"VISION API: YOLO results = {results}"
        )

        objects = scene_analyzer.describe(
            results
        )

        print(
            f"VISION API: Detected objects = {objects}"
        )

        navigation = navigator.analyze(
            objects
        )

        print(
            f"VISION API: Navigation = {navigation}"
        )

        return {
            "success": True,
            "objects": objects,
            "navigation": navigation
        }

    except Exception as e:

        print(
            f"VISION API ERROR: {e}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        camera_service.release()
# ==========================================================
# FACE DETECTION / RECOGNITION
# ==========================================================

@router.get("/face")
def detect_faces():

    try:

        print("FACE API: Opening camera...")

        camera_service.open()

        print("FACE API: Warming up camera...")

        # --------------------------------------------------
        # Read several frames.
        # This gives the webcam time to initialize.
        # --------------------------------------------------

        faces = []

        for i in range(5):

            frame = camera_service.get_frame()

            print(
                f"FACE API: Processing frame {i + 1}/5..."
            )

            detected_faces = face_recognizer.detect(
                frame
            )

            if detected_faces:

                faces = detected_faces

                print(
                    f"FACE API: Found {len(faces)} face(s)."
                )

                break

        # --------------------------------------------------
        # Remove embeddings before returning JSON
        # --------------------------------------------------

        clean_faces = []

        for face in faces:

            clean_faces.append(
                {
                    "bbox": face["bbox"],
                    "confidence": face["confidence"],
                    "name": face["name"]
                }
            )

        print(
            f"FACE API: Final faces = {clean_faces}"
        )

        return {
            "success": True,
            "faces": clean_faces,
            "count": len(clean_faces)
        }

    except Exception as e:

        print(
            f"FACE API ERROR: {e}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        camera_service.release()
# ==========================================================
# NAVIGATION
# ==========================================================
@router.get("/navigation")
def navigation():

    try:

        print("NAVIGATION API: Opening camera...")

        camera_service.open()

        # ==================================================
        # CAMERA WARM-UP
        # ==================================================

        print("NAVIGATION API: Warming up camera...")

        frame = None

        for i in range(5):

            frame = camera_service.get_frame()

            print(
                f"NAVIGATION API: Warm-up frame {i + 1}/5"
            )

        # ==================================================
        # YOLO OBJECT DETECTION
        # ==================================================

        print("NAVIGATION API: Running YOLO...")

        results = object_detector.detect(
            frame
        )

        # ==================================================
        # SCENE ANALYSIS
        # ==================================================

        objects = scene_analyzer.describe(
            results
        )

        print(
            f"NAVIGATION API: YOLO objects = {objects}"
        )

        # ==================================================
        # CHECK CENTER OBJECTS
        # ==================================================

        center_objects = [
            obj
            for obj in objects
            if obj["position"] == "center"
        ]

        # ==================================================
        # WALL DETECTION
        #
        # Only run wall detection when there is no
        # YOLO object in the center.
        # ==================================================

        wall_detections = []

        if not center_objects:

            print(
                "NAVIGATION API: Running wall detection..."
            )

            wall_detections = wall_detector.detect(
                frame
            )

        # ==================================================
        # POLE DETECTION
        # ==================================================

        pole_detections = []

        important_yolo_objects = {
            "person",
            "car",
            "bus",
            "truck",
            "motorcycle",
            "bicycle",
            "dog",
            "cat",
            "chair",
            "bench",
            "table"
        }

        has_important_object = any(
            obj["label"] in important_yolo_objects
            for obj in objects
        )

        if not has_important_object:

            print(
                "NAVIGATION API: Running pole detection..."
            )

            pole_detections = pole_detector.detect(
                frame
            )

        # ==================================================
        # ADD WALL AND POLE DETECTIONS
        # ==================================================

        objects.extend(
            wall_detections
        )

        objects.extend(
            pole_detections
        )

        # ==================================================
        # OBJECT PRIORITY
        # ==================================================

        important_objects = object_priority.filter(
            objects
        )

        print(
            f"NAVIGATION API: Important objects = "
            f"{important_objects}"
        )

        # ==================================================
        # NAVIGATION ANALYSIS
        # ==================================================

        navigation_message = navigator.analyze(
            important_objects
        )

        print(
            f"NAVIGATION API: {navigation_message}"
        )

        # ==================================================
        # RESPONSE
        # ==================================================

        return {
            "success": True,
            "objects": important_objects,
            "navigation": navigation_message
        }

    except Exception as e:

        print(
            f"NAVIGATION API ERROR: {e}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        camera_service.release()
        
    
    
    
    
    # ==========================================================
# OBJECT DETECTION FROM UPLOADED IMAGE
# ==========================================================
@router.post("/detect-image")
async def detect_image(file: UploadFile = File(...)):

    try:

        print("IMAGE API: Receiving image...")

        # --------------------------------------------------
        # Read uploaded image
        # --------------------------------------------------

        image_data = await file.read()

        print(
            f"IMAGE API: Received {len(image_data)} bytes."
        )

        # --------------------------------------------------
        # Convert bytes to NumPy array
        # --------------------------------------------------

        np_array = np.frombuffer(
            image_data,
            np.uint8
        )

        # --------------------------------------------------
        # Decode image using OpenCV
        # --------------------------------------------------

        frame = cv2.imdecode(
            np_array,
            cv2.IMREAD_COLOR
        )

        if frame is None:

            raise HTTPException(
                status_code=400,
                detail="Invalid image."
            )

        print(
            f"IMAGE API: Image decoded successfully. "
            f"Size = {frame.shape}"
        )

        # --------------------------------------------------
        # YOLO DETECTION
        # --------------------------------------------------

        print(
            "IMAGE API: Running YOLO..."
        )

        results = object_detector.detect(
            frame
        )

        # --------------------------------------------------
        # SCENE ANALYSIS
        # --------------------------------------------------

        objects = scene_analyzer.describe(
            results
        )

        print(
            f"IMAGE API: Detected objects = {objects}"
        )

        # --------------------------------------------------
        # NAVIGATION
        # --------------------------------------------------

        navigation = navigator.analyze(
            objects
        )

        print(
            f"IMAGE API: Navigation = {navigation}"
        )

        # --------------------------------------------------
        # RESPONSE
        # --------------------------------------------------

        return {
            "success": True,
            "objects": objects,
            "navigation": navigation
        }

    except HTTPException:
        raise

    except Exception as e:

        print(
            f"IMAGE API ERROR: {e}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
