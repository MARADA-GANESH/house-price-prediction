import joblib

model = joblib.load("models/model.pkl")

prediction = model.predict([[2000,3,2]])

print(prediction)