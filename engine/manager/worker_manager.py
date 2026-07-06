from threading import Lock

from engine.utils.logger import logger
from engine.workers.camera_worker import CameraWorker


class WorkerManager:

    def __init__(self):

        self._workers = {}

        self._lock = Lock()

    def start_worker(self, camera, connection):
        # print("workermanager - > " ,camera,connection)
        camera_id = str(camera.id)

        with self._lock:

            if camera_id in self._workers:

                logger.warning(
                    f"Worker already running : {camera.name}"
                )
                return

            worker = CameraWorker(
                camera=camera,
                connection=connection
            )

            worker.start()

            self._workers[camera_id] = worker

            logger.success(
                f"Worker Created : {camera.name}"
            )

    def stop_worker(self, camera_id: str):

        camera_id = str(camera_id)

        with self._lock:

            worker = self._workers.get(camera_id)

            if worker is None:

                logger.warning(
                    f"Worker not found : {camera_id}"
                )
                return

            worker.stop()

            del self._workers[camera_id]

            logger.success(
                f"Worker Removed : {camera_id}"
            )

    def restart_worker(self, camera, connection):

        logger.info(
            f"Restarting Worker : {camera.name}"
        )

        self.stop_worker(camera.id)

        self.start_worker(camera, connection)

    def get_worker(self, camera_id: str):

        return self._workers.get(str(camera_id))

    def get_all_workers(self):

        return self._workers.copy()

    def total_workers(self):

        return len(self._workers)

    def stop_all(self):

        logger.warning("Stopping All Workers...")

        with self._lock:

            for worker in list(self._workers.values()):

                worker.stop()

            self._workers.clear()
    def sync_camera(self, camera, connection):

        camera_id = str(camera.id)

        worker = self.get_worker(camera_id)

        # Camera inactive (ai_enabled=False means camera should not be processed)
        if not camera.ai_enabled:

            logger.info(
                f"Camera '{camera.name}' is inactive (ai_enabled=False)."
            )

            if worker:
                self.stop_worker(camera_id)

            return

        # No active connection
        if (
            connection is None
            or not connection.is_active
            or connection.status != "connected"
        ):

            logger.info(
                f"No active connection for '{camera.name}'."
            )

            if worker:
                self.stop_worker(camera_id)

            return

        # Worker already exists
        if worker:

            logger.info(
                f"Restarting worker : {camera.name}"
            )

            self.restart_worker(
                camera,
                connection
            )

            return

        # Worker doesn't exist
        logger.info(
            f"Starting worker : {camera.name}"
        )

        self.start_worker(
            camera,
            connection
        )
    logger.success("All Workers Stopped")