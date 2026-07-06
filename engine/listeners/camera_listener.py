import threading

from engine.models.camera_model import cameras_collection

from engine.repositories.camera_repo import CameraRepo
from engine.repositories.connection_repo import ConnectionRepo

from engine.manager.worker_manager import WorkerManager

from engine.utils.logger import logger


class CameraListener:

    def __init__(self, worker_manager: WorkerManager):

        self.worker_manager = worker_manager

        self.camera_repo = CameraRepo()
        self.connection_repo = ConnectionRepo()

        self.thread = None

    def start(self):

        self.thread = threading.Thread(
            target=self.listen,
            daemon=True
        )

        self.thread.start()

        logger.success("Camera Listener Started")

    def listen(self):

        pipeline = [
            {
                "$match": {
                    "operationType": {
                        "$in": [
                            "insert",
                            "update",
                            "replace"
                        ]
                    }
                }
            }
        ]

        with cameras_collection.watch(
            pipeline=pipeline,
            full_document="updateLookup"
        ) as stream:

            for change in stream:

                try:

                    logger.info(
                        f"Camera Event : {change['operationType']}"
                    )

                    camera_id = str(
                        change["documentKey"]["_id"]
                    )

                    # Repository decides whether camera is valid
                    camera = self.camera_repo.get_camera_by_id(
                        camera_id
                    )


                    # Camera no longer eligible
                    if camera is None:

                        self.worker_manager.stop_worker(
                            camera_id
                        )

                        continue

                    # Connection may or may not exist
                    connection = self.connection_repo.get_connection_by_shop_id(
                        camera.shop_id
                    )

                    # Let WorkerManager decide everything
                    self.worker_manager.sync_camera(
                        camera,
                        connection
                    )

                except Exception as e:

                    logger.exception(e)