
pipeline {
    agent any

    parameters {
        choice(
            name: 'TEST_SUITE',
            choices: [ 'regression','smoke', 'sanity'],
            description: 'Select the test suite to execute'
        )

        choice(
            name: 'WORKERS',
            choices: ['1', '2', '4'],
            description: 'Select the number of parallel workers'
        )
    }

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
                bat 'if exist allure-results rmdir /s /q allure-results'

                bat "venv\\Scripts\\python.exe -m pytest -v -m ${params.TEST_SUITE} -n ${params.WORKERS} --alluredir=allure-results"
            }
        }
    }

    post {
        always {
            bat 'if not exist allure-results mkdir allure-results'
            bat 'echo Project=OpenCart Automation> allure-results\\environment.properties'
            bat 'echo Framework=Playwright with Python and Pytest>> allure-results\\environment.properties'
            bat 'echo Test Runner=Jenkins>> allure-results\\environment.properties'
            bat 'echo Python=3.14.5>> allure-results\\environment.properties'
            bat 'echo Pytest=9.2.0>> allure-results\\environment.properties'
            bat 'echo Browser=Chromium>> allure-results\\environment.properties'
            bat 'echo Operating System=Windows 11>> allure-results\\environment.properties'
            bat "echo Test Suite=${params.TEST_SUITE}>> allure-results\\environment.properties"
            bat "echo Parallel Workers=${params.WORKERS}>> allure-results\\environment.properties"

            allure([
                commandline: 'Allure 2.46.1',
                results: [[path: 'allure-results']]
            ])

            archiveArtifacts artifacts: 'allure-results/**',
                allowEmptyArchive: true,
                fingerprint: true
        }
    }
}
