from datetime import datetime
from typing import Literal, Optional, Annotated, Union

from pydantic import BaseModel, Field, BeforeValidator, ConfigDict, model_validator

PyObjectId = Annotated[str, BeforeValidator(str)]


class AgentConfig(BaseModel):
    type: Literal["agent"] = "agent"
    agent_id: Optional[str] = None
    token: Optional[str] = None


class PublicRTSPConfig(BaseModel):
    type: Literal["public_rtsp"] = "public_rtsp"
    host: str = Field(..., min_length=3, max_length=255)
    port: int = Field(..., gt=0, le=65535)
    username: str = Field(..., min_length=1, max_length=100)
    password: Optional[str] = Field(None, max_length=100, exclude=True)

    device_brand: Optional[str] = Field(None, max_length=50)
    device_model: Optional[str] = Field(None, max_length=100)

    stream_path: Optional[str] = Field(None, max_length=255)


class StreamPushConfig(BaseModel):
    type: Literal["stream_push"] = "stream_push"
    push_url: Optional[str] = Field(None, min_length=5, max_length=500)


ConnectionConfig = Annotated[
    Union[AgentConfig, PublicRTSPConfig, StreamPushConfig],
    Field(discriminator="type")
]


class Base(BaseModel):

    shop_id: PyObjectId

    type: Literal[
        "agent",
        "public_rtsp",
        "stream_push",
        "pending"
    ] = "pending"

    status: Literal[
        "connecting",
        "connected",
        "disconnected",
        "error"
    ] = "connecting"

    config: Optional[ConnectionConfig] = None

    is_active: bool = True
    config_version : int = 1
    soft_delete: bool = False

    @model_validator(mode="before")
    @classmethod
    def _inject_config_type(cls, data):
        """Inject the connection type into the config dict so the
        discriminated union can resolve the correct config model.
        MongoDB documents don't store 'type' inside config, so we
        derive it from the parent connection's 'type' field."""
        if isinstance(data, dict):
            conn_type = data.get("type")
            config = data.get("config")
            if isinstance(config, dict) and conn_type and "type" not in config:
                data["config"] = {**config, "type": conn_type}
        return data

class Return(Base):
    id: PyObjectId = Field(validation_alias="_id")

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )

