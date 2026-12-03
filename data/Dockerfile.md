FROM python:3.10-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 3000

RUN python save_model.py

CMD ["bentoml", "serve", "service:svc", "--host", "0.0.0.0", "--port", "3000"]