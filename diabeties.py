import joblib

def Predict_Diabeties(input):
    model = joblib.load('saved/Rmodel.pkl')
    result = model.predict(input)
    return result 