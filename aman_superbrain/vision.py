"""Optional computer vision module using OpenCV and YOLO object detection."""

from __future__ import annotations

import importlib


class VisionSystem:
    """Runs live camera object detection when camera and packages are available."""

    def __init__(self, model_name: str = "yolov8n.pt", enabled: bool = True) -> None:
        self.enabled = enabled
        self.model_name = model_name
        self.cv2 = None
        self.model = None

    def _initialize(self) -> None:
        try:
            self.cv2 = importlib.import_module("cv2")
            ultralytics = importlib.import_module("ultralytics")
            self.model = ultralytics.YOLO(self.model_name)
        except Exception:
            self.cv2 = None
            self.model = None

    @property
    def available(self) -> bool:
        return self.cv2 is not None and self.model is not None

    def detect_from_webcam(self, camera_index: int = 0) -> list[str]:
        if self.enabled and not self.available:
            self._initialize()
        if not self.available:
            return []

        cap = self.cv2.VideoCapture(camera_index)
        if not cap.isOpened():
            return []

        seen_labels: set[str] = set()

        while True:
            ok, frame = cap.read()
            if not ok:
                break

            results = self.model(frame, verbose=False)
            annotated = frame

            for result in results:
                annotated = result.plot()
                for box in result.boxes:
                    cls_id = int(box.cls.item())
                    seen_labels.add(self.model.names[cls_id])

            self.cv2.imshow("AMAN Vision - press q to quit", annotated)
            if self.cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        self.cv2.destroyAllWindows()
        return sorted(seen_labels)
