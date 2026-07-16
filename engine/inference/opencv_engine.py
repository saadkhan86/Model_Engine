from typing import Any
import time
import cv2

from engine.inference.base import BaseInferenceEngine
from engine.services.rtsp_service import RTSPService
from engine.utils.logger import logger


class OpenCVEngine(BaseInferenceEngine):

    RECONNECT_DELAY = 5

    def __init__(self, camera, connection):

        super().__init__(camera, connection)

        self.rtsp_url: str | None = None
        self.capture: cv2.VideoCapture | None = None

    def start(self) -> None:

        self.rtsp_url = RTSPService.build(self.connection)

        logger.info(
            f"Opening stream : {self.camera.name}"
        )

        self.capture = cv2.VideoCapture(
            self.rtsp_url
        )

        if not self.capture.isOpened():

            self.capture.release()
            self.capture = None

            raise RuntimeError(
                f"Unable to open stream : {self.camera.name}"
            )

        logger.success(
            f"Stream Connected : {self.camera.name}"
        )

    def process(self):

        if not self.is_alive():

            if not self.reconnect():
                return None

        success, frame = self.capture.read()

        if not success:

            logger.warning(
                f"Frame read failed : {self.camera.name}"
            )

            if not self.reconnect():
                return None

            return None

        return frame
    def stop(self) -> None:

        if self.capture is not None:

            self.capture.release()

            self.capture = None

            logger.info(
                f"Stream Released : {self.camera.name}"
            )

    def reconnect(self) -> bool:

        logger.warning(
            f"Reconnecting : {self.camera.name}"
        )

        self.stop()

        time.sleep(self.RECONNECT_DELAY)

        try:

            self.start()

            logger.success(
                f"Reconnected : {self.camera.name}"
            )

            return True

        except Exception as e:

            logger.warning(
                f"Reconnect failed : {self.camera.name}"
            )

            logger.exception(e)

            return False

    def is_alive(self) -> bool:

        return (
            self.capture is not None
            and self.capture.isOpened()
        )