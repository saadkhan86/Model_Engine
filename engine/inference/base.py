from abc import ABC, abstractmethod
from typing import Any


class BaseInferenceEngine(ABC):
    
    def __init__(self, camera, connection):

        self.camera = camera
        self.connection = connection

    @abstractmethod
    def start(self) -> None:
        """
        Initialize inference engine.
        """
        raise NotImplementedError("Subclasses must implement this method")

    @abstractmethod
    def stop(self) -> None:
        """
        Release all resources.
        """
        raise NotImplementedError("Subclasses must implement this method")

    @abstractmethod
    def process(self) -> Any:
        """
        Read next frame, run inference,
        and return detection results.
        """
        raise NotImplementedError("Subclasses must implement this method")
    
    @abstractmethod

    def reconnect(self):
        """ Reconnect if an error occured while opening a stream """
        raise NotImplementedError("Subclass must implement this method")

    def is_alive(self):
        """ Check if the engine is alive """
        raise NotImplementedError("Subclass must implement this method")