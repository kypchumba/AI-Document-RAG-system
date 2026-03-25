from fastapi import APIRouter, File, HTTPException, Request, UploadFile

from backend.schemas import HealthResponse, QueryRequest, QueryResponse, UploadResponse


router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check(request: Request) -> HealthResponse:
    pipeline = request.app.state.pipeline
    return HealthResponse(
        status="ok",
        indexed_chunks=pipeline.index_size,
        indexed_documents=pipeline.document_count,
    )


@router.post("/upload", response_model=UploadResponse)
async def upload_document(request: Request, file: UploadFile = File(...)) -> UploadResponse:
    pipeline = request.app.state.pipeline
    try:
        return await pipeline.ingest(file)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:  # pragma: no cover
        raise HTTPException(status_code=500, detail=f"Failed to process document: {exc}") from exc


@router.post("/query", response_model=QueryResponse)
async def query_documents(request: Request, payload: QueryRequest) -> QueryResponse:
    pipeline = request.app.state.pipeline
    try:
        return pipeline.query(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
