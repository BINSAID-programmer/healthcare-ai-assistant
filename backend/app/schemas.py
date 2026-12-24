from pydantic import BaseModel, Field, ConfigDict


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str = Field(min_length=2, max_length=2000)


class SourceReference(BaseModel):
    document_id: str
    title: str
    publisher: str
    url: str
    reviewed_on: str


class ChatResponse(BaseModel):
    answer: str
    evidence_found: bool
    sources: list[SourceReference] = Field(default_factory=list)
    safety_flags: list[str] = Field(default_factory=list)
    disclaimer: str
