# JobPulse

![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?logo=kubernetes&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/github/license/r0s3mrcx/jobpulse)

A lightweight Kubernetes application that runs scheduled jobs and exposes their status through a FastAPI service.

The project combines Kubernetes Deployments, CronJobs, ConfigMaps, Persistent Volumes, Docker and FastAPI into a small operational workflow.

# Architecture

```text
                 every 5 minutes
        +----------------------+
        |      CronJob         |
        |       job.py         |
        +----------+-----------+
                   |
                   | writes
                   v
      +-----------------------------+
      | PersistentVolumeClaim       |
      |     /data/status.json       |
      +-------------+---------------+
                    ^
                    | reads
                    |
        +-----------+-----------+
        |      FastAPI API      |
        | Deployment + Service  |
        +-----------+-----------+
                    |
                 ClusterIP
                    |
                 Client
```

# Components

## API

- FastAPI application
- Health endpoint
- Status endpoint
- Reads the shared status file
- Configuration through ConfigMap

## CronJob

Runs every five minutes and writes a JSON status file into the shared volume.

## Kubernetes

- Deployment
- Service
- ConfigMap
- PersistentVolume
- PersistentVolumeClaim
- Liveness Probe
- Readiness Probe

# Project Structure

```text
jobpulse/
│
├── app/
│   ├── main.py
│   ├── job.py
│   └── requirements.txt
│
├── k8s/
│   ├── 00-namespace.yaml
│   ├── configmap.yaml
│   ├── persistent-volume.yaml
│   ├── persistent-volume-claim.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   └── cronjob.yaml
│
├── Dockerfile
├── README.md
├── LICENSE
└── .gitignore
```

# Requirements

- Docker
- Minikube
- kubectl

# How to Run

Clone the repository.

```bash
git clone https://github.com/r0s3mrcx/jobpulse.git

cd jobpulse
```

Start Minikube.

```bash
minikube start
```

Build the Docker image.

```bash
docker build -t jobpulse:latest .
```

Load the image into Minikube.

```bash
minikube image load jobpulse:latest
```

Deploy the Kubernetes resources.

```bash
kubectl apply -f k8s/
```

Verify the deployment.

```bash
kubectl get all -n jobpulse
```

Forward the Service.

```bash
kubectl port-forward svc/jobpulse-svc 8000:8000 -n jobpulse
```

# Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| STATUS_FILE_PATH | Shared status file location | /data/status.json |

# API

Health endpoint.

```bash
curl http://localhost:8000/health
```

Status endpoint.

```bash
curl http://localhost:8000/status
```

# Kubernetes Resources

| Resource | Purpose |
|----------|---------|
| Namespace | Resource isolation |
| ConfigMap | Application configuration |
| PersistentVolume | Storage |
| PersistentVolumeClaim | Shared storage |
| Deployment | FastAPI application |
| Service | Internal networking |
| CronJob | Scheduled execution |

# Useful Commands

List Pods.

```bash
kubectl get pods -n jobpulse
```

View logs.

```bash
kubectl logs deployment/jobpulse-api -n jobpulse
```

List Jobs.

```bash
kubectl get jobs -n jobpulse
```

List CronJobs.

```bash
kubectl get cronjob -n jobpulse
```

Describe a Pod.

```bash
kubectl describe pod <pod-name> -n jobpulse
```

Delete the project.

```bash
kubectl delete namespace jobpulse
```

# License

This project is licensed under the MIT License.

See the LICENSE file for details.