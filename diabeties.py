import joblib
import os

def Predict_Diabeties(input):
    model_path = os.path.join(os.path.dirname(__file__), "saved", "Rmodel.pkl")
    model = joblib.load(model_path)
    result = model.predict(input)
    return result