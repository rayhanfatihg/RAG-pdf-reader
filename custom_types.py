import pydantic

class RAGChunkSrc(pydantic.BaseModel):
    chunk: list[str]
    source_id: str = None


class RAGUpsertResult(pydantic.BaseModel):
    ingested: int


class RAGSearchResult(pydantic.BaseModel):
    contexts: list[str]
    sources: list[str]   

class RQGQueryResult(pydantic.BaseModel):
    answer: str
    sources: list[str]
    num_contexts: int