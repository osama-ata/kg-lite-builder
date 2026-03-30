from pydantic import BaseModel, Field
from fastapi import Form
from typing import Optional


class SourceScanExtractParams(BaseModel):
    source_url: Optional[str] = Field(None, description="Source URL")
    model: str = Field(..., description="Model name")

    source_type: Optional[str] = Field(None, description="Source type")

    access_token: Optional[str] = Field(None, description="Access token")
    file_name: Optional[str] = Field(None, description="File name")
    allowedNodes: Optional[str] = Field(None, description="Allowed nodes")
    allowedRelationship: Optional[str] = Field(
        None, description="Allowed relationships"
    )
    token_chunk_size: Optional[int] = Field(None, description="Token chunk size")
    chunk_overlap: Optional[int] = Field(None, description="Chunk overlap")
    chunks_to_combine: Optional[int] = Field(None, description="Chunks to combine")
    language: Optional[str] = Field(None, description="Language")
    retry_condition: Optional[str] = Field(None, description="Retry condition")
    additional_instructions: Optional[str] = Field(
        None, description="Additional instructions"
    )
    embedding_provider: Optional[str] = Field(None, description="Embedding provider")
    embedding_model: Optional[str] = Field(None, description="Embedding model")


def get_source_scan_extract_params(
    model: str = Form(...),
    source_type: Optional[str] = Form(None),
    source_url: Optional[str] = Form(None),
    file_name: Optional[str] = Form(None),
    access_token: Optional[str] = Form(None),
    allowedNodes: Optional[str] = Form(None),
    allowedRelationship: Optional[str] = Form(None),
    token_chunk_size: Optional[int] = Form(None),
    chunk_overlap: Optional[int] = Form(None),
    chunks_to_combine: Optional[int] = Form(None),
    language: Optional[str] = Form(None),
    retry_condition: Optional[str] = Form(None),
    additional_instructions: Optional[str] = Form(None),
    embedding_provider: Optional[str] = Form(None),
    embedding_model: Optional[str] = Form(None),
) -> SourceScanExtractParams:
    return SourceScanExtractParams(
        source_type=source_type,
        source_url=source_url,
        model=model,
        file_name=file_name,
        access_token=access_token,
        allowedNodes=allowedNodes,
        allowedRelationship=allowedRelationship,
        token_chunk_size=token_chunk_size,
        chunk_overlap=chunk_overlap,
        chunks_to_combine=chunks_to_combine,
        language=language,
        retry_condition=retry_condition,
        additional_instructions=additional_instructions,
        embedding_provider=embedding_provider,
        embedding_model=embedding_model,
    )
