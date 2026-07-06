import threading
import time

from engine.services.rtsp_service import RTSPService
from engine.utils.logger import logger


class CameraWorker:

    def __init__(self, camera, connection):

        self.camera = camera
        self.connection = connection
        self.rtsp_url = None
        self.thread = None
        self.running = False

    def start(self):

        if self.running:
            logger.warning(
                f"Worker already running : {self.camera.id}"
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

        self.running = False

        if self.thread is not None:
            self.thread.join(timeout=5)

        logger.warning(
            f"Worker Stopped : {self.camera.name}"
        )

    def restart(self):

        self.stop()
        self.start()

    def run(self):

        logger.info(
            f"Running Worker : {self.camera.name}"
        )

        try:
            self.rtsp_url =  RTSPService.build(self.connection)
            logger.success(
                f"RTSP Resolved [{self.camera.name}] -> {self.rtsp_url}"
            )

        except Exception as e:

            logger.exception(e)
            return

        while self.running:

            try:

                logger.info(
                    f"""
                    Camera    : {self.camera.name}
                    Shop ID   : {self.camera.shop_id}
                    RTSP URL  : {self.rtsp_url}
                    Status    : Running
                    """ 
                )

                # ======================================
                # Future Pipeline
                #
                # DeepStream Pipeline
                # ↓
                # PeopleNet
                # ↓
                # NvDCF Tracker
                # ↓
                # VideoMAE
                # ↓
                # ActivityService
                # ======================================

                time.sleep(20)

            except Exception as e:

                logger.exception(e)

                time.sleep(20)