# GitHub Actions builds an ARM64 Docker image, pushes it to Amazon ECR, and deploys to an ECS Fargate service running Django with Gunicorn, with logs in CloudWatch.

A DevOps project demonstrating automated deployment of a Django application using Docker, Amazon ECR, Amazon ECS Fargate, and GitHub Actions.

## Project Overview

This project implements an automated CI/CD pipeline that validates, containerizes, and deploys a Django application to AWS ECS Fargate.

Whenever code is pushed to the `main` branch, GitHub Actions automatically runs Django checks and tests, builds a Docker image, pushes it to Amazon ECR, and deploys the new image to Amazon ECS.

## Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
GitHub Actions
   |
   +---- Django CI
   |       |
   |       +---- Install dependencies
   |       +---- Django checks
   |       +---- Run tests
   |
   +---- Docker Build
   |       |
   |       v
   |    Amazon ECR
   |       |
   |       v
   +---- ECS Deployment
           |
           v
      Amazon ECS Fargate
           |
           v
      Django Application
```

## Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, Django |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Container Registry | Amazon ECR |
| Container Orchestration | Amazon ECS |
| Compute | AWS Fargate |
| Cloud Platform | AWS |
| Application Server | Gunicorn |
| Static Files | WhiteNoise |
| Version Control | Git and GitHub |

## AWS Infrastructure

| Resource | Configuration |
|---|---|
| Region | ap-southeast-2 |
| ECR Repository | django-app |
| ECS Cluster | django-cluster1 |
| ECS Service | django-task-service |
| Task Definition | django-task1 |
| Container Name | django-container1 |
| Container Port | 8000 |
| CPU | 256 |
| Memory | 512 MiB |
| Architecture | ARM64 |

## CI/CD Pipeline

The pipeline contains three jobs:

### 1. Django Continuous Integration

- Checks out the source code.
- Sets up Python 3.13.
- Installs application dependencies.
- Runs Django system checks.
- Executes Django tests.

### 2. Docker Build and Amazon ECR Push

- Authenticates with AWS.
- Logs in to Amazon ECR.
- Builds an ARM64 Docker image.
- Tags the image using the Git commit SHA.
- Pushes the image to Amazon ECR.

### 3. Amazon ECS Deployment

- Retrieves the image URI from the previous job.
- Generates an ECS task definition dynamically.
- Registers the new task-definition revision.
- Updates the existing ECS service.
- Waits for service stability.

## Repository Structure

```text
django-ecs-fargate/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── django_app/
├── home/
├── Dockerfile
├── requirements.txt
├── manage.py
├── README.md
└── docs/
    └── Django_ECS_ECR_CICD_Project_Documentation.docx
```

## Deployment Process

1. Clone the repository.
2. Configure the Django application.
3. Build and test the Docker image locally.
4. Create the ECR repository.
5. Configure the ECS cluster, task definition, and service.
6. Configure the IAM deployment permissions.
7. Add AWS credentials as GitHub repository secrets.
8. Configure the GitHub Actions workflow.
9. Push changes to the `main` branch.
10. Monitor the GitHub Actions workflow and ECS deployment.

## GitHub Secrets

Configure the following repository secrets:

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`

Never commit AWS credentials or other sensitive information to the repository.

## Troubleshooting and Improvements

During development, the following issues were investigated and addressed:

- Corrected the Gunicorn WSGI module path.
- Investigated Docker container startup failures.
- Identified a missing `/health/` endpoint returning HTTP 404.
- Corrected GitHub Actions YAML syntax errors.
- Fixed image URI output passing between workflow jobs.
- Generated the ECS task definition dynamically inside the workflow.


## Future Improvements

- Configure HTTPS using AWS Certificate Manager.
- Integrate an Application Load Balancer.
- Improve Django production security settings.
- Use GitHub OIDC for AWS authentication.
- Implement automated rollback.
- Add monitoring and alerting.

## Project Status

GitHub Actions CI/CD workflow: Successfully executed, as reported during project development.

ECS application health and public accessibility should be verified independently.

---

**Developed as a hands-on DevOps and AWS cloud deployment project.**
