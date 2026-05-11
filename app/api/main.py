from fastapi import FastAPI, HTTPException
from celery.result import AsyncResult
from prometheus_fastapi_instrumentator import Instrumentator

from internal.models.schemas import ClinicalInferenceRequest, TaskResponse, InferenceResult
from internal.queue.tasks import process_clinical_notes_task
from internal.queue.celery_app import celery_app

app = FastAPI(title="Clinical Inference Agent API", version="1.0.0")

# Instrument the app with default Prometheus metrics, exposing /metrics
Instrumentator().instrument(app).expose(app)

@app.post("/analyze", response_model=TaskResponse)
async def submit_analysis(request: ClinicalInferenceRequest):
    """
    Accepts clinical notes, submits them to the background worker, and returns a Task ID.
    """
    # .delay() is the Celery magic command that sends it to Redis instead of running it here
    task = process_clinical_notes_task.delay(request.patient_id, request.clinical_notes)
    
    return {"task_id": task.id, "status": "Processing"}

@app.get("/results/{task_id}", response_model=InferenceResult)
async def get_results(task_id: str):
    """
    Checks Redis for the status of a specific task.
    """
    task_result = AsyncResult(task_id, app=celery_app)
    
    if task_result.state == 'PENDING':
        return {"task_id": task_id, "status": "Pending", "result": None}
    elif task_result.state == 'STARTED':
        return {"task_id": task_id, "status": "In Progress", "result": None}
    elif task_result.state == 'SUCCESS':
        return {"task_id": task_id, "status": "Completed", "result": task_result.result}
    elif task_result.state == 'FAILURE':
        return {"task_id": task_id, "status": "Failed", "result": {"error": str(task_result.info)}}
    else:
        return {"task_id": task_id, "status": task_result.state, "result": None}