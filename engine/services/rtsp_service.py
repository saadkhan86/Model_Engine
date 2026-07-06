from engine.error_handler.custom_exception import CustomException
from urllib.parse import quote

from engine.schemas.connection_schema import (
    PublicRTSPConfig,
    StreamPushConfig,
    AgentConfig,
)


class RTSPService:

    @classmethod
    def build(cls, connection) -> str:

        if connection.config is None:
            raise CustomException(
                "Connection configuration is missing.",
                400
            )
        match connection.type:
            case "public_rtsp":
                return cls._public_rtsp(connection.config)

            case "stream_push":
                return cls._stream_path(connection.config)

            case "agent":
                return cls._agent(connection.config)

            case _:
                raise CustomException(
                    f"Unsupported connection type: {connection.type}",
                    400
                )

    @staticmethod
    def _public_rtsp(config: PublicRTSPConfig) -> str:
        password  = config.password or  ''
        username = config.username or ''
        return (
            f"rtsp://"
            f"{username}:{password}"
            f"@{config.host}:{config.port}/"
            f"{config.stream_path}"
        )

    @staticmethod
    def _stream_path(config: StreamPushConfig) -> str:

        return config.push_url

    @staticmethod
    def _agent(config: AgentConfig) -> str:
        #TODO: Implement Agent connection
        raise NotImplementedError(
            "Agent connection is not implemented yet."
        )