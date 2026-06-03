
from __future__ import annotations
from fastapi.responses import JSONResponse
from fastapi import FastAPI
from schema.user_input import UserInput
from model.model import predict , model,MODEL_VERSION
from schema.prediction_response import PredictionResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Insurance Premium Prediction API"}



#machine readable
@app.get("/health")
def health_check():
    return {"status": "ok", 
    "model_version": MODEL_VERSION,
    "model_loaded" : model is not None
    }

@app.post("/predict",response_model = PredictionResponse)
def predict_premium(data: UserInput):
    user_input ={'bmi': data.bmi,
          'age_group': data.age_group,
          'lifestyle_risk': data.Lifestyle_risk,
          'city_tier' : data.city_tier,
          'income_lpa' : data.income_lpa,
          'occupation' : data.occupation.lower().replace('-', '').replace(' ', '_')
         }
    

    try:
        prediction = predict(user_input)
        return JSONResponse(status_code = 200, content = {'predicted_category' : prediction})
    except Exception as e:
        return JSONResponse(status_code = 500, content = {'error' : str(e)})

