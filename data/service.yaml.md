apiVersion: v1
kind: Service
metadata:
  name: house-price-service
spec:
  selector:
    app: house-price
  ports:
    - protocol: TCP
      port: 3000
      targetPort: 3000
  type: NodePort