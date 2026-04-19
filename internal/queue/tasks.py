from internal.queue.celery_app import celery_app
from internal.agent.graph import run_clinical_agent

@celery_app.task(bind=True, name="process_clinical_notes")
def process_clinical_notes_task(self, patient_id: str, clinical_notes: str):
    """
    This function runs in the background Celery worker pod, totally 
    independent of the FastAPI web server.
    """
    # Call the actual agent logic
    result = run_clinical_agent(patient_id=patient_id, clinical_notes=clinical_notes)
    
    return result