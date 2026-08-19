import json
from datetime import datetime

def dataframe_records(df):
    return [] if df is None or df.empty else df.to_dict(orient="records")

def timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")
