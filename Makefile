.PHONY: dev build push k8s-apply tf-init tf-apply

DOCKER_REGISTRY = bittush8789
VERSION = latest

dev:
	docker-compose up --build

build:
	docker build -t $(DOCKER_REGISTRY)/secureshop-backend:$(VERSION) ./backend
	docker build -t $(DOCKER_REGISTRY)/secureshop-frontend:$(VERSION) ./frontend

push:
	docker push $(DOCKER_REGISTRY)/secureshop-backend:$(VERSION)
	docker push $(DOCKER_REGISTRY)/secureshop-frontend:$(VERSION)

tf-init:
	cd infra/terraform && terraform init

tf-apply:
	cd infra/terraform && terraform apply -auto-approve

k8s-apply:
	kubectl apply -f infra/kubernetes/base.yaml
	kubectl apply -f infra/kubernetes/backend.yaml
	kubectl apply -f infra/kubernetes/frontend.yaml
	kubectl apply -f infra/kubernetes/scaling-ingress.yaml

monitoring:
	helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
	helm repo update
	helm install prometheus prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace
