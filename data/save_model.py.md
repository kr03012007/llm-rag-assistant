import joblib
import bentoml

model = joblib.load("model.pkl")

bentoml.sklearn.save_model(
    "house_price_prediction",
    model
)

print("Model saved successfully!")