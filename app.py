from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"Hello": "Aplikasi ini sudah berjalan dengan baik ya!"}

@app.get("/health")
def cek_kesehatan():
    return {"status": "aman,bray!"}
