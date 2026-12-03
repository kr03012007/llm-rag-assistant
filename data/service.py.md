import bentoml
import numpy as np
from bentoml.io import JSON

model = bentoml.sklearn.get("house_price_prediction:latest")
runner = model.to_runner()

svc = bentoml.Service(
    "house_price_service",
    runners=[runner]
)

@svc.api(input=JSON(), output=JSON())
async def predict(input_data):
    print(input_data)
    print(type(input_data))

    result = await runner.predict.async_run(
        np.array([input_data])
    )

    return float(result[0])