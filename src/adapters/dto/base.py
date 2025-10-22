import uuid

from pydantic import BaseModel, ConfigDict


class BaseRequestDTO(BaseModel):

    pass


class BaseResponseDTO(BaseModel):

    model_config: ConfigDict = ConfigDict(
        from_attributes=True, populate_by_name=True
    )


class ResponseMsgDTO(BaseResponseDTO):

    message: str


class ResponseIdDTO(BaseResponseDTO):

    id: uuid.UUID
