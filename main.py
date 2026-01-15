from fastapi import FastAPI, File, UploadFile
import pandas as pd
from io import StringIO
import json

app = FastAPI()

@app.post('/top-threats')
def terrorist_pipeline(file: UploadFile = File(...)):
    contents = file.file.read()
    s = str(contents,'utf-8')
    data = StringIO(s) 
    df = pd.read_csv(data)
    data.close()
    file.file.close()
    return json.loads(df.head().to_json())
