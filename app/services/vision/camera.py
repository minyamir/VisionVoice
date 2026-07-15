import cv2


class CameraService:

    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.cap = None

    def open(self):
        self.cap = cv2.VideoCapture(self.camera_index)

        if not self.cap.isOpened():
            raise Exception("Unable to open camera.")

        return True

    def get_frame(self):

        if self.cap is None:
            raise Exception("Camera is not opened.")

        success, frame = self.cap.read()

        if not success:
            raise Exception("Unable to capture frame.")

        return frame

    def release(self):

        if self.cap is not None:
            self.cap.release()
            cv2.destroyAllWindows()


camera_service = CameraService()