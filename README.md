# FinPay DevSecOps Pipeline

[![FinPay DevSecOps Pipeline](https://github.com/itsSuryaa/finpay-devsecops-pipeline/actions/workflows/devsecops.yml/badge.svg)](https://github.com/itsSuryaa/finpay-devsecops-pipeline/actions/workflows/devsecops.yml)

An automated, 6-stage **Shift-Left DevSecOps CI/CD pipeline** securing a containerised Python FastAPI financial microservice and its AWS Terraform infrastructure—built at ₹0 infrastructure cost using GitHub Actions.

## Pipeline Architecture

```mermaid
flowchart LR
    A[Git Push / PR] --> B[1. Gitleaks<br/>Secret Scan]
    A --> C[2. Semgrep<br/>SAST + Custom Rules]
    A --> D[3. Checkov<br/>Terraform IaC Scan]
    A --> E[4. OPA Conftest<br/>Dockerfile Policy]
    A --> F[5. Trivy<br/>Container CVE + CycloneDX SBOM]
    B & C & E --> G[6. OWASP ZAP<br/>Live DAST Scan]
