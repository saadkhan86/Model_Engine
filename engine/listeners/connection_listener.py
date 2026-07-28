import threading

from engine.models.connection_model import (
    connection_model as connections_collection
)

from engine.repositories.camera_repo import CameraRepo
from engine.repositories.connection_repo import ConnectionRepo

from engine.manager.worker_manager import WorkerManager
from engine.utils.to_object_id import to_object_id
from engine.utils.logger import logger


class ConnectionListener:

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

        logger.success("Connection Listener Started")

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

        with connections_collection.watch(
            pipeline=pipeline,
            full_document="updateLookup"
        ) as stream:

            for change in stream:

                try:

                    operation = change["operationType"]

                    logger.info(
                        f"Connection Event : {operation}"
                    )

                    document = change["fullDocument"]

                    connection_id = str(document["_id"])
                    shop_id = str(document["shop_id"])

                    # Sab cameras nikaalo (active cameras repo filter karega)
                    cameras = self.camera_repo.get_cameras_by_shop_id(
                        to_object_id(shop_id)
                    )

                    logger.info(
                        f"Found {len(cameras)} cameras for shop {shop_id}"
                    )

                    # Repository business rules apply karegi.
                    # Agar connection invalid hai to None milega.
                    connection = self.connection_repo.get_connection_by_id(
                        connection_id
                    )

                    if connection is None:

                        logger.warning(
                            f"Connection became inactive for shop {shop_id}"
                        )

                    for camera in cameras:

                        self.worker_manager.sync_camera(
                            camera=camera,
                            connection=connection
                        )

                except Exception as e:

                    logger.exception(e)