"""
RAG Pipeline — LangChain + Gemini + pgvector
Implementación completa en Sprint 2.
"""
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)


async def query_rag(query: str, top_k: int = None) -> str:
    """
    Consulta el corpus arqueológico y genera interpretación contextualizada.

    Args:
        query: Descripción de los motivos a interpretar
        top_k: Número de fragmentos a recuperar (default: settings.RAG_TOP_K)

    Returns:
        Interpretación cultural generada por Gemini
    """
    k = top_k or settings.RAG_TOP_K
    logger.info(f"[RAG] Consultando corpus. Query: {query[:80]}...")

    # TODO Sprint 2: Implementar cadena completa
    #
    # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
    # from langchain_community.vectorstores.pgvector import PGVector
    # from langchain.chains import RetrievalQA
    #
    # embeddings = GoogleGenerativeAIEmbeddings(
    #     model=settings.GEMINI_EMBED_MODEL,
    #     google_api_key=settings.GOOGLE_API_KEY,
    # )
    # vectorstore = PGVector(
    #     connection_string=settings.DATABASE_URL.replace("+asyncpg", ""),
    #     embedding_function=embeddings,
    #     collection_name="document_chunks",
    # )
    # llm = ChatGoogleGenerativeAI(
    #     model=settings.GEMINI_MODEL,
    #     google_api_key=settings.GOOGLE_API_KEY,
    # )
    # chain = RetrievalQA.from_chain_type(
    #     llm=llm,
    #     retriever=vectorstore.as_retriever(search_kwargs={"k": k}),
    # )
    # result = await chain.ainvoke({"query": query})
    # return result["result"]

    return "[RAG pendiente de implementación — Sprint 2]"


async def ingest_document(file_path: str, source_type: str = "icanh_report") -> int:
    """
    Ingesta un documento al corpus vectorial.

    Returns:
        Número de chunks indexados
    """
    logger.info(f"[RAG] Ingiriendo documento: {file_path}")

    # TODO Sprint 2: Implementar ingesta
    #
    # from langchain_community.document_loaders import PyPDFLoader, TextLoader
    # from langchain.text_splitter import RecursiveCharacterTextSplitter
    #
    # loader = PyPDFLoader(file_path) if file_path.endswith(".pdf") else TextLoader(file_path)
    # docs = loader.load()
    # splitter = RecursiveCharacterTextSplitter(chunk_size=512, chunk_overlap=50)
    # chunks = splitter.split_documents(docs)
    # vectorstore.add_documents(chunks)
    # return len(chunks)

    return 0
