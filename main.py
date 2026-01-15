from fastapi import FastAPI, File, UploadFile

app = FastAPI()

@app.post('/top-threats')
def terrorist_pipeline(uploaded_file: UploadFile = File(...)):
    return uploaded_file