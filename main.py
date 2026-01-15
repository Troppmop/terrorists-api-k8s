from fastapi import FastAPI, File, UploadFile
import pandas as pd
from io import StringIO
import json

from models import Terrorist

app = FastAPI()

@app.post('/top-threats')
def terrorist_pipeline(file: UploadFile = File(...)):
    contents = file.file.read()
    s = str(contents,'utf-8')
    data = StringIO(s) 
    df = pd.read_csv(data)
    data.close()
    file.file.close()
    sort_by_danger = df.sort_values('danger_rate', ascending=False)
    top_five_danger = sort_by_danger.head(5)
    response = top_five_danger.to_dict()

    return response