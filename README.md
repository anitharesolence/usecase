# Containerized Microservices Deployment

Two services:
- api (Flask, port 5000) - /api/message, /health
- web (Flask, port 8080) - calls api via http://api:5000, /health

## Files
- api/Dockerfile, web/Dockerfile - multi-stage, non-root user, HEALTHCHECK
- docker-compose.yml - runs both, web waits for api to be healthy
- k8s/api.yaml - Deployment (2 replicas, probes, resource limits) + ClusterIP Service
- k8s/web.yaml - Deployment (2 replicas, probes, resource limits) + LoadBalancer Service
- evidence/ - command outputs and screenshots

## Run with Docker Compose
docker build -t api:1.0 ./api
docker build -t web:1.0 ./web
docker compose up -d
curl http://localhost:8080

## Image scan
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy image --severity HIGH,CRITICAL api:1.0

## Run on Kubernetes
kubectl apply -f k8s/
kubectl get pods,svc
curl http://localhost:8080

## Service discovery
web reaches api by the Service name: http://api:5000

## Health-check demo
kubectl delete pod -l app=api   -> Kubernetes recreates pods automatically

## Rollback demo
kubectl set env deployment/api FAIL_HEALTH=true   -> new pod fails health check, old pods keep serving
kubectl rollout undo deployment/api               -> back to the healthy version
