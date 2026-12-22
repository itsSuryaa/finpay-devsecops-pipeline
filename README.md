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
```

## Security Gates Implemented

| Stage | Tool | Category | Enforcement / Output |
| :--- | :--- | :--- | :--- |
| **1. Secret Scanning** | Gitleaks | Credential Leak Prevention | Scans full Git history; fails build on leaked keys/tokens |
| **2. SAST** | Semgrep | Static Code Analysis | Runs Python rulesets + custom rule blocking `eval()`/`exec()` |
| **3. IaC Security** | Checkov | Cloud Misconfiguration | Audits AWS S3 Terraform configs (encryption, public access block, versioning) |
| **4. Policy-as-Code** | OPA Conftest | Container Governance | Rego policies blocking `:latest` base images and enforcing non-root `USER` |
| **5. Container & SBOM** | Trivy | Supply Chain Security | Blocks `HIGH`/`CRITICAL` CVEs; exports CycloneDX SBOM artifact |
| **6. DAST** | OWASP ZAP | Runtime Security | Spins up live container and runs baseline scan; exports HTML report artifact |

## Real-World CVE Remediation Highlight
During pipeline testing, **Trivy** blocked the build (`exit code 1`) after detecting **`CVE-2025-47273`** (HIGH severity path traversal in bundled `setuptools 70.3.0`) inside `python:3.12-slim`.
* **Fix:** Migrated to a **multi-stage `python:3.12-alpine` build** that installs dependencies into an isolated virtual environment and strips `pip`, `setuptools`, `wheel`, and `ensurepip` from the final non-root runtime image—achieving 0 High/Critical CVEs.

## Artifacts Generated on Every Run
* **`finpay-sbom`**: CycloneDX JSON Software Bill of Materials.
* **`zap-dast-report`**: Full OWASP ZAP HTML dynamic scan report.
