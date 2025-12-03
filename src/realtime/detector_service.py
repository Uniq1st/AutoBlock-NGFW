from fastapi import FastAPI
import joblib, numpy as np
from pydantic import BaseModel
import uvicorn

artifact = joblib.load("artifacts/isoforest.joblib")
scaler = artifact["scaler"]
model = artifact["model"]

class Flow(BaseModel):
    pkt_count: float
    pkt_mean_len: float
    iat_mean: float

app = FastAPI()

@app.post("/score")
def score(f: Flow):
    arr = np.array([[f.pkt_count, f.pkt_mean_len, f.iat_mean]])
    arr_s = scaler.transform(arr)
    score = model.decision_function(arr_s)[0]
    pred = model.predict(arr_s)[0]
    return {"score": float(score), "is_anomaly": int(pred == -1)}

if __name__ == "__main__":
    uvicorn.run("src.realtime.detector_service:app", host="0.0.0.0", port=9000)
