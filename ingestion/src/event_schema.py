from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, Field, IPvAnyAddress, field_validator


class NetworkConnectionEvent(BaseModel):
    """Canonical network connection event."""

    model_config = ConfigDict(extra="forbid")

    event_time: datetime
    uid: str = Field(min_length=1)

    source_ip: IPvAnyAddress
    source_port: int = Field(ge=0, le=65535)

    destination_ip: IPvAnyAddress
    destination_port: int = Field(ge=0, le=65535)

    protocol: str = Field(min_length=1)
    service: str = ""

    duration: float = Field(ge=0)

    source_bytes: int = Field(ge=0)
    destination_bytes: int = Field(ge=0)

    source_packets: int = Field(ge=0)
    destination_packets: int = Field(ge=0)

    connection_state: str = ""

    @field_validator("event_time")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("event_time must include a timezone")

        return value.astimezone(timezone.utc)
