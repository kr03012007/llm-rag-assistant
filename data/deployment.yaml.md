apiVersion: apps/v1
kind: Deployment
metadata:
  name: house-price-deployment
spec:
  replicas: 1
  selector:
    matchLabels:
      app: house-price
  template:
    metadata:
      labels:
        app: house-price
    spec:
      containers:
      - name: house-price
        image: venikrishna13/house-price-service:1.0
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 3000