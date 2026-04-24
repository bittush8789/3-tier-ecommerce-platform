# 🛒 SecureShop: Enterprise 3-Tier E-Commerce Software Delivery Platform

[![DevSecOps Pipeline](https://github.com/bittush8789/3-tier-ecommerce-platform/actions/workflows/devsecops.yml/badge.svg)](https://github.com/bittush8789/3-tier-ecommerce-platform/actions/workflows/devsecops.yml)
[![Kubernetes](https://img.shields.io/badge/kubernetes-%23326ce5.svg?style=flat&logo=kubernetes&logoColor=white)](https://kubernetes.io/)
[![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=flat&logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)
[![Terraform](https://img.shields.io/badge/terraform-%235835CC.svg?style=flat&logo=terraform&logoColor=white)](https://www.terraform.io/)

**SecureShop** is an industry-standard, production-grade e-commerce platform architected for high availability, security, and scalability. This project demonstrates a complete Cloud Native transformation of a full-stack application.

---

## 🏗️ Enterprise Architecture

```mermaid
graph TD
    User([🌐 End User]) --> R53[🛡️ AWS Route53]
    R53 --> CF[🚀 CloudFront CDN]
    CF --> WAF[🛡️ AWS WAF]
    WAF --> ALB[⚖️ AWS ALB Ingress]
    
    subgraph "AWS EKS Cluster (Private Subnet)"
        ALB --> NGINX[🕸️ NGINX Ingress Controller]
        NGINX --> FE_Svc[🖥️ Frontend Service]
        FE_Svc --> FE_Pods[Frontend Pods x3]
        
        NGINX --> BE_Svc[⚙️ Backend Service]
        BE_Svc --> BE_Pods[Backend API Pods x3]
        
        BE_Pods --> Redis[(💾 Elasticache Redis)]
        BE_Pods --> RDS[(📊 Amazon RDS PostgreSQL)]
    end
    
    subgraph "DevOps & Observability"
        GH[🐙 GitHub] --> GHA[🚀 GitHub Actions]
        GHA --> ECR[📦 Amazon ECR]
        GHA --> Sonar[🔍 SonarQube]
        
        Argo[♾️ ArgoCD] -->|Sync| EKS
        Prom[📈 Prometheus] --> Grafana[📊 Grafana]
        Loki[📜 Grafana Loki] --> Grafana
    end
```

---

## 🌟 Key Features

- **🚀 High Availability**: Multi-AZ AWS EKS deployment with 3+ replicas per service.
- **🛡️ DevSecOps Pipeline**: Automated Gitleaks, Trivy, and SonarQube scanning.
- **🏗️ Infrastructure as Code**: Full VPC, EKS, RDS, and Redis provisioning via Terraform.
- **♾️ GitOps Delivery**: ArgoCD integration for automated K8s state synchronization.
- **📉 Auto-Scaling**: Horizontal Pod Autoscaler (HPA) based on CPU/Memory metrics.
- **📈 Observability**: Pre-configured Prometheus & Grafana dashboards for cluster health.

---

## 🛠️ Tech Stack

| Domain | Technology |
| :--- | :--- |
| **Cloud** | AWS (EKS, RDS, ECR, S3, Route53, WAF) |
| **Orchestration** | Kubernetes, Helm v3 |
| **Infrastructure** | Terraform |
| **CI/CD** | GitHub Actions, Jenkins, GitLab CI, CircleCI, ArgoCD (GitOps) |
| **Security** | Trivy, Gitleaks, SonarQube, RBAC, NetworkPolicies |
| **Monitoring** | Prometheus, Grafana, Loki |
| **Backend** | FastAPI (Python 3.11), SQLAlchemy |
| **Frontend** | Next.js 16 (App Router), Tailwind CSS |

---

## 🚀 Quick Start

### 1. Local Development
```bash
make dev
```

### 2. Infrastructure Provisioning
```bash
make tf-init
make tf-apply
```

### 3. Kubernetes Deployment
```bash
make k8s-apply
```

---

## 📁 Repository Structure
```text
.
├── .github/workflows/    # GitHub Actions pipelines
├── .gitlab-ci.yml        # GitLab CI configuration
├── .circleci/            # CircleCI configuration
├── Jenkinsfile           # Jenkins Declarative Pipeline
├── backend/               # FastAPI Application (Production Dockerfile)
├── frontend/              # Next.js Application (Production Dockerfile)
├── infra/
│   ├── terraform/         # AWS Infrastructure as Code
│   ├── kubernetes/        # K8s Manifests (Deployments, HPA, Ingress)
│   ├── helm/              # Modular Helm charts
│   ├── monitoring/        # Prometheus & Grafana configs
│   └── argocd/            # ArgoCD Application definitions
├── scripts/               # Automation scripts (Backup/Restore)
├── docs/                  # Architecture & Interview documentation
└── Makefile               # Automation entrypoint
```

---

## 🔒 Security Posture
- **Non-Root Containers**: All services run as a restricted user.
- **Read-Only Root Filesystem**: Prevents runtime malware injection.
- **Network Isolation**: Strict NetworkPolicies limiting pod-to-pod communication.
- **Automated Scanning**: Zero-tolerance policy for secrets in code and high-risk CVEs.

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author
**Bittu Sharma** - *Software Engineer / DevOps Specialist*
- GitHub: [@bittusharma](https://github.com/bittusharma)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

---
*Built with ❤️ to define the gold standard of Kubernetes deployments.*
