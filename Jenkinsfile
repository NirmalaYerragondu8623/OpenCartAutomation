
pipeline {
    agent any

    stages {
        stage('Check Jenkins Environment') {
            steps {
                bat 'echo Checking Jenkins environment...'
                bat 'python --version'
                bat 'git --version'
                bat 'allure --version'
            }
        }

        stage('Create Python Virtual Environment') {
            steps {
                bat 'python -m venv venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'venv\\Scripts\\python.exe -m pip install --upgrade pip'
                bat 'venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Install Playwright Browser') {
            steps {
                bat 'venv\\Scripts\\python.exe -m playwright install chromium'
            }
        }

        stage('Run Automation Tests') {
            steps {
                bat 'venv\\Scripts\\python.exe -m pytest -v --alluredir=allure-results'
            }
        }
    }

    post {
        always {
            allure([
                commandline: 'Allure 2.46.1',
                results: [[path: 'allure-results']]
            ])
        }
    }
}
