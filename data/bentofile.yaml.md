service: "service:svc"

labels:
  owner: krishnaveni
  project: house-price-prediction

include:
  - "*.py"
  - "*.json"
  - "*.pkl"

python:
  packages:
    - bentoml==1.2.0
    - scikit-learn
    - numpy