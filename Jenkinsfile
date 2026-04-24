pipeline {
    agent any

    environment {
        DOCKER_REGISTRY = "bittush8789"
        APP_NAME = "secureshop"
        ECR_REGISTRY = credentials('ECR_REGISTRY_URL')
        AWS_REGION = "ap-south-1"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Security Scanning') {
            parallel {
                stage('Gitleaks') {
                    steps {
                        sh 'gitleaks detect --source . --verbose'
                    }
                }
                stage('Trivy FS') {
                    steps {
                        sh 'trivy fs --severity HIGH,CRITICAL .'
                    }
                }
            }
        }

        stage('Build & Push Backend') {
            steps {
                script {
                    docker.withRegistry("https://${ECR_REGISTRY}", "ecr:ap-south-1:aws-credentials") {
                        def backendImage = docker.build("${ECR_REGISTRY}/${APP_NAME}-backend:${env.BUILD_NUMBER}", "./backend")
                        backendImage.push()
                    }
                }
            }
        }

        stage('Build & Push Frontend') {
            steps {
                script {
                    docker.withRegistry("https://${ECR_REGISTRY}", "ecr:ap-south-1:aws-credentials") {
                        def frontendImage = docker.build("${ECR_REGISTRY}/${APP_NAME}-frontend:${env.BUILD_NUMBER}", "./frontend")
                        frontendImage.push()
                    }
                }
            }
        }

        stage('Trivy Image Scan') {
            steps {
                sh "trivy image --severity HIGH,CRITICAL ${ECR_REGISTRY}/${APP_NAME}-backend:${env.BUILD_NUMBER}"
            }
        }

        stage('Deploy to Staging') {
            steps {
                sh "helm upgrade --install ${APP_NAME} ./infra/helm/secureshop --namespace staging --set images.backend.tag=${env.BUILD_NUMBER} --set images.frontend.tag=${env.BUILD_NUMBER}"
            }
        }

        stage('Approval') {
            steps {
                input message: "Deploy to Production?", ok: "Deploy"
            }
        }

        stage('Deploy to Production') {
            steps {
                sh "helm upgrade --install ${APP_NAME} ./infra/helm/secureshop --namespace production --set images.backend.tag=${env.BUILD_NUMBER} --set images.frontend.tag=${env.BUILD_NUMBER}"
            }
        }
    }

    post {
        always {
            cleanWs()
        }
        failure {
            echo "Pipeline failed. Check logs."
        }
    }
}
