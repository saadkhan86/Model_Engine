from abc import ABC, abstractmethod
from typing import Any


class BaseDetector(ABC):

    def __init__(self):

        self.model = None

    @abstractmethod
    def load_model(self) -> None:
        """
        Load AI model into memory.
        """
        ...

    @abstractmethod
    def detect(self, frame: Any):

        """
        Run inference.
        """

        ...

    @abstractmethod
    def unload_model(self) -> None:
        """
        Release GPU / CPU resources.
        """
        ...