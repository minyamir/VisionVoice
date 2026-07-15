import cv2


class Visualizer:

    def draw(self, frame, results):

        height, width = frame.shape[:2]

        for result in results:

            for box in result.boxes:

                cls = int(box.cls[0])
                conf = float(box.conf[0])

                label = result.names[cls]

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                center_x = (x1 + x2) / 2
                box_width = x2 - x1

                # -----------------------------
                # Position
                # -----------------------------
                if center_x < width / 3:
                    position = "LEFT"

                elif center_x > width * 2 / 3:
                    position = "RIGHT"

                else:
                    position = "CENTER"

                # -----------------------------
                # Distance
                # -----------------------------
                if box_width > width * 0.5:
                    distance = "VERY CLOSE"

                elif box_width > width * 0.25:
                    distance = "CLOSE"

                else:
                    distance = "FAR"

                # Draw rectangle
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                text = f"{label} {conf:.2f}"

                cv2.putText(
                    frame,
                    text,
                    (x1, y1 - 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

                text2 = f"{position} | {distance}"

                cv2.putText(
                    frame,
                    text2,
                    (x1, y1 - 8),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (255, 255, 0),
                    2
                )

        return frame


visualizer = Visualizer()