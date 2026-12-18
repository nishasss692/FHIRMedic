from fastapi import FastAPI

app = FastAPI(
    title="FHIRMedic",
    description="Self-Healing Healthcare Infrastructure",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "FHIRMedic"}
