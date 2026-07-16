import threading
import time

from engine.inference.opencv_engine import OpenCVEngine
from engine.utils.logger import logger


class CameraWorker:

    def __init__(self, camera, connection):

        self.camera = camera
        self.connection = connection

        self.thread = None
        self.running = False

        self.engine = OpenCVEngine(
            camera=self.camera,
            connection=self.connection
        )

    def start(self):

        if self.running:

            logger.warning(
                f"Worker already running : {self.camera.name}"
            )

            return

        self.running = True

        self.thread = threading.Thread(
            target=self.run,
            daemon=True
        )

        self.thread.start()

        logger.success(
            f"Worker Started : {self.camera.name}"
        )

    def stop(self):

        if not self.running:
            return

        logger.info(
            f"Stopping Worker : {self.camera.name}"
        )

        self.running = False

        if self.thread is not None:

            self.thread.join(timeout=5)

        self.engine.stop()

        logger.success(
            f"Worker Stopped : {self.camera.name}"
        )

    def restart(self):

        self.stop()
        self.start()

    def run(self):

        logger.info(
            f"Running Worker : {self.camera.name}"
        )

        while self.running:

            try:
                frame = self.engine.process()

                if frame is None:

                    time.sleep(20)

                    continue

                print(frame.shape)


            except Exception as e:

                logger.exception(e)

                time.sleep(5)