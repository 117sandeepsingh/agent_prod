from pydantic import BaseModel, Field

class ClinicalInferenceRequest(BaseModel):
    patient_id: str = Field(..., description="Unique identifier for the patient")
    clinical_notes: str = Field(..., description="Raw clinical text or symptoms")

class TaskResponse(BaseModel):
    task_id: str
    status: str

class InferenceResult(BaseModel):
    task_id: str
    status: str
    result: dict | None = None