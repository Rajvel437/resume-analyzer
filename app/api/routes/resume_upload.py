from fastapi import APIRouter,UploadFile,File,Depends
import logging
from app.utils.exract_text_from_doc import extract_text_from_document
from app.utils.text_splitter import split_text
from app.core.dependecies import embedding_service
from app.services.embedding_service import EmbeddingService
from app.db.vector_store import store_embeddings


router = APIRouter()

@router.post("/doc_upload")
async def upload_document(
    file:UploadFile,
    embedding_service:EmbeddingService = Depends(embedding_service)
):
    try:
        extracted_text = await extract_text_from_document(file.file)
        chunks_splitted = await split_text(extracted_text)
        res = embedding_service.create_embeddings(chunks_splitted)
        store_embeddings(chunks_splitted,res)

    except Exception as e:
        logging.error("error occured while uploading document")

