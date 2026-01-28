from typing import Union
import fastapi
from fastapi import FastAPI
import pandas as pd
import plotly.express as px
import plotly


app = FastAPI()


@app.get("/")
def read_root():
    return fastapi.responses.RedirectResponse("/docs/")


@app.get("/logs/")
def get_logs():
    df = pd.read_csv("./data/test.log", header=None, names=["datetime", "temperature"])
    return df.head(5)

@app.get("/plot/")
def get_plot():
    df = pd.read_csv("./data/test.log", header=None, names=["datetime", "temperature"])
    fig = px.line(df, x="datetime", y="temperature")    
    return fastapi.responses.HTMLResponse(plotly.io.to_html(fig))