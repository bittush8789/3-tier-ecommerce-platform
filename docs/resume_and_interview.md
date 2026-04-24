# Secure 3-Tier E-Commerce Platform on Kubernetes

## Resume Bullet Points

*   **Architected and deployed** a highly available 3-tier e-commerce platform using **FastAPI (Python)**, **Next.js (React)**, and **PostgreSQL**, handling complex state management with **Zustand** and **Redis** for cart and session caching.
*   **Engineered a robust DevSecOps pipeline** utilizing **GitHub Actions**, integrating **Trivy** for container vulnerability scanning and **TruffleHog** for secret detection, achieving 0 critical vulnerabilities before deployment.
*   **Provisioned scalable cloud infrastructure** on **AWS EKS** using **Terraform**, managing VPCs, public/private subnets, and node groups to ensure high availability and fault tolerance.
*   **Implemented enterprise-grade Kubernetes security** by enforcing non-root containers, read-only root filesystems, and integrating **OWASP Core Rule Set** via NGINX Ingress annotations.
*   **Designed comprehensive API security** with JWT-based authentication, role-based access control (RBAC), and robust data validation using **Pydantic** and **SQLAlchemy**.

---

## Interview Explanation Guide

### 1. "Can you explain the architecture of your e-commerce platform?"
**Answer:** "It's a modern 3-tier architecture. The presentation tier is built with Next.js and Tailwind CSS for a responsive, SEO-friendly UI. The logic tier is a FastAPI backend handling business rules, authentication, and routing. The data tier consists of PostgreSQL for persistent, relational data like users and orders, and Redis for fast, ephemeral data like shopping carts. Everything is containerized with Docker and orchestrated using Kubernetes, specifically on AWS EKS, provisioned via Terraform."

### 2. "How did you implement security in this project?"
**Answer:** "I implemented a 'shift-left' DevSecOps approach. In the code, I used JWT for stateless authentication and hashed passwords using bcrypt. In the CI/CD pipeline (GitHub Actions), I integrated Trivy to scan Docker images and dependencies for vulnerabilities, and TruffleHog to prevent secret leaks. On the infrastructure side, the Kubernetes pods are configured to run as non-root users with read-only filesystems. Finally, the NGINX Ingress controller is configured to use the OWASP ModSecurity Core Rule Set to protect against common web exploits like SQL injection and XSS."

### 3. "Why did you choose FastAPI and Next.js?"
**Answer:** "I chose FastAPI for the backend because of its high performance, automatic Swagger documentation generation, and seamless integration with Pydantic for data validation, which speeds up development and reduces bugs. I chose Next.js for the frontend because its App Router provides excellent server-side rendering (SSR) capabilities, which is crucial for SEO in an e-commerce context, and it integrates perfectly with Tailwind CSS for rapid UI development."

### 4. "How did you handle infrastructure deployment?"
**Answer:** "I used Infrastructure as Code (IaC) with Terraform to provision the AWS environment. The Terraform scripts create a custom VPC with public and private subnets across multiple availability zones, and deploy an EKS cluster into the private subnets for security. For deploying the applications into Kubernetes, I created Kubernetes manifests for Deployments, Services, PVCs, and Ingress."
