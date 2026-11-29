
pipeline {
    agent any

    stages {
        stage('Check Jenkins Environment') {
            steps {
                bat 'echo Checking Jenkins environment...'
                bat 'whoami'

                bat 'where python || echo Python not found in PATH'
                bat 'python --version'

                bat 'where git || echo Git not found in PATH'
                bat 'git --version'

                bat 'where allure || echo Allure not found in PATH'
                bat 'allure --version'
            }
        }
    }
}
