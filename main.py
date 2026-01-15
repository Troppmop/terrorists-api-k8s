from fastapi import FastAPI, File, UploadFile
import pandas as pd
from io import StringIO
import json

from models import Terrorist
from db import my_col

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
    top_five_dict = top_five_danger.to_dict()
    response = {
        'count': 5,
        'top': top_five_dict
    }
    for i in response['top']:
        my_col.insert_one(i)
    
    return response