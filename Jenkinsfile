pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    ./venv/bin/pip install -r requirements.txt
                    ./venv/bin/pip install pytest pytest-cov flake8
                '''
            }
        }

        stage('Test') {
            steps {
                sh './venv/bin/python -m pytest -v'
            }
        }

        stage('Code Quality') {
            steps {
                sh './venv/bin/flake8 app.py'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t python-app .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f python-container || true
                    docker run -d --name python-container -p 8000:8000 python-app
                '''
            }
        }
    }
}
