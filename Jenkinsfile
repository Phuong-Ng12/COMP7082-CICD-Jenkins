pipeline {
    agent any

    triggers {
        githubPush()
    }

    environment {
        IMAGE_NAME     = 'sample-python-app'
        CONTAINER_NAME = 'sample-python-app'
        APP_PORT       = '5000'
    }

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip -q
                    pip install -r requirements-dev.txt -q
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    mkdir -p reports
                    pytest -v \
                        --junitxml=reports/junit.xml \
                        --cov=app --cov-report=term-missing --cov-report=xml:reports/coverage.xml
                '''
            }
            post {
                always {
                    junit 'reports/junit.xml'
                }
            }
        }

        stage('Build Docker image') {
            steps {
                sh '''
                    docker build \
                        -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                        -t ${IMAGE_NAME}:latest .
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f ${CONTAINER_NAME} 2>/dev/null || true
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        --restart unless-stopped \
                        -p ${APP_PORT}:5000 \
                        ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Smoke test') {
            steps {
                sh '''
                    for i in $(seq 1 10); do
                        if curl -fsS http://localhost:${APP_PORT}/health; then
                            echo
                            echo "Deployed build #${BUILD_NUMBER} is healthy"
                            exit 0
                        fi
                        sleep 2
                    done
                    echo "Health check failed"
                    docker logs ${CONTAINER_NAME} || true
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded - app running at http://localhost:${APP_PORT}"
        }
        failure {
            echo 'Pipeline failed - check the stage logs above.'
        }
        always {
            sh '''
                docker images ${IMAGE_NAME} --format "{{.Tag}}" \
                  | grep -E '^[0-9]+$' | sort -rn | tail -n +4 \
                  | xargs -r -I{} docker rmi ${IMAGE_NAME}:{} || true
            '''
        }
    }
}
