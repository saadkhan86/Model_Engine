import time

from engine.database.database import connect
from engine.utils.logger import logger
from engine.repositories.camera_repo import CameraRepo
from engine.repositories.connection_repo import ConnectionRepo
from engine.manager.worker_manager import WorkerManager
from engine.listeners.camera_listener import CameraListener
from engine.listeners.connection_listener import ConnectionListener


worker_manager = WorkerManager()

connection_repo = ConnectionRepo()
camera_repo = CameraRepo()

connection_listener = ConnectionListener(worker_manager)
camera_listener = CameraListener(worker_manager)


def server():

    logger.info("Starting Compute Engine...")

    connect()

    logger.success("Mongo Connected")

    # Load active connections
    connections = connection_repo.get_all_active_connections()

    connection_map = {
        str(connection.shop_id): connection
        for connection in connections
    }

    # Load active cameras
    cameras = camera_repo.get_all_active_cameras()

    logger.info(f"Loaded {len(cameras)} cameras")
    logger.info(f"Loaded {len(connections)} connections")

    # Start workers
    for camera in cameras:

        connection = connection_map.get(str(camera.shop_id))

        if connection is None:

            logger.warning(
                f"No active connection found for {camera.name}"
            )

            continue

        worker_manager.start_worker(
            camera,
            connection
        )

    logger.success(
        f"{worker_manager.total_workers()} workers started."
    )

    camera_listener.start()
    connection_listener.start()

    logger.success("Listeners Started")
    logger.success("Compute Engine is running...")

    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        logger.warning("Shutdown signal received...")

        worker_manager.stop_all()

        logger.success("Engine stopped gracefully.")


if __name__ == "__main__":
    server()