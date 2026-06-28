from fastapi import FastAPI

app = FastAPI(title="Medication Voice Assistant API")

@app.get("/")
def root():
    return {"message": "Backend is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}