import logging
import re
from langchain_core.documents import Document
from langchain_neo4j import Neo4jGraph
from langchain_text_splitters import TokenTextSplitter

from src.shared.common_fn import get_value_from_env

logging.basicConfig(format="%(asctime)s - %(message)s", level="INFO")


class CreateChunksofDocument:
    """
    Class to handle splitting a list of documents (pages) into smaller chunks.
    """

    def __init__(self, pages: list[Document], graph: Neo4jGraph):
        """
        Initialize the chunk creator.

        Args:
            pages (list[Document]): List of langchain Document objects representing pages.
            graph (Neo4jGraph): Neo4j graph connection object.
        """
        self.pages = pages
        self.graph = graph

    def split_file_into_chunks(
        self, token_chunk_size: int, chunk_overlap: int, email: str
    ):
        """
        Split a list of documents (pages) into chunks of fixed token size.

        Args:
            token_chunk_size (int): Number of tokens per chunk.
            chunk_overlap (int): Number of tokens to overlap between chunks.
            email (str): User email for chunk limiting logic.

        Returns:
            list[Document]: List of langchain Document chunks.
        """
        # fallback defaults when values are missing
        default_chunk_size = get_value_from_env("DEFAULT_CHUNK_SIZE", 1000, "int")
        default_overlap = get_value_from_env("DEFAULT_CHUNK_OVERLAP", 50, "int")

        if token_chunk_size is None or token_chunk_size <= 0:
            logging.warning(
                "token_chunk_size not provided or invalid (%s), using default %s",
                token_chunk_size,
                default_chunk_size,
            )
            token_chunk_size = default_chunk_size

        if chunk_overlap is None or chunk_overlap < 0:
            logging.warning(
                "chunk_overlap not provided or invalid (%s), using default %s",
                chunk_overlap,
                default_overlap,
            )
            chunk_overlap = default_overlap

        if chunk_overlap >= token_chunk_size:
            chunk_overlap = max(0, token_chunk_size // 3)
            logging.warning(
                "chunk_overlap >= chunk_size; adjusted chunk_overlap to %s",
                chunk_overlap,
            )

        logging.info("Split file into smaller chunks")
        text_splitter = TokenTextSplitter(
            chunk_size=token_chunk_size, chunk_overlap=chunk_overlap
        )
        max_token_chunk_size = get_value_from_env("MAX_TOKEN_CHUNK_SIZE", 10000, "int")
        chunk_to_be_created = int(max_token_chunk_size / token_chunk_size)
        normalized_email = (email or "").strip().lower() or None
        is_neo4j_user = bool(
            normalized_email and normalized_email.endswith("@neo4j.com")
        )

        chunks = []
        first_metadata = self.pages[0].metadata

        if "page" in first_metadata:
            # PDF or paginated document
            for i, document in enumerate(self.pages):
                page_number = i + 1
                for chunk in text_splitter.split_documents([document]):
                    chunks.append(
                        Document(
                            page_content=chunk.page_content,
                            metadata={"page_number": page_number},
                        )
                    )

        else:
            logging.info("No metadata found for pages, proceeding with normal chunking")
            chunks = text_splitter.split_documents(self.pages)

        logging.info("Total chunks created: %d", len(chunks))
        if not is_neo4j_user and len(chunks) > chunk_to_be_created:
            chunks = chunks[:chunk_to_be_created]
            logging.info(
                "Non Neo4j user - limiting chunks to %d from %d",
                chunk_to_be_created,
                len(chunks),
            )

        return chunks
