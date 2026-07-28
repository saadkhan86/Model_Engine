from typing import Any

from engine.detectors.base_detector import BaseDetector
from engine.utils.logger import logger


class PeopleNetDetector(BaseDetector):

    def __init__(self):

        super().__init__()
    
        self.load_model()

    def load_model(self) -> None:

        logger.info(
            "Loading PeopleNet model..."
        )

        # Future:
        # DeepStream
        # TensorRT Engine
        # TRT Runtime

        self.model = "PeopleNet"

        logger.success(
            "PeopleNet Loaded"
        )

    def detect(self, frame: Any):

        if self.model is None:

            raise RuntimeError(
                "PeopleNet is not loaded."
            )

        # Future:
        #
        # detections = self.model(frame)

        detections = []

        return detections

    def unload_model(self) -> None:

        self.model = None

        logger.info(
            "PeopleNet Unloaded"
        )