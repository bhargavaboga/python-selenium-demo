pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
    }

    parameters {
        choice(name: 'BROWSER', choices: ['chrome', 'firefox', 'edge'], description: 'Browser to run the tests on')
        string(name: 'BASE_URL', defaultValue: 'https://www.yatra.com', description: 'Application URL under test')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run tests') {
            steps {
                // Tests run headless on the agent; a non-zero exit marks the build unstable, not failed,
                // so the report is always published.
                catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                    sh '''
                        . .venv/bin/activate
                        pytest --browser ${BROWSER} --url ${BASE_URL} --headless \
                               --html=reports/report.html --self-contained-html
                    '''
                }
            }
        }
    }

    post {
        always {
            // Report plus failure screenshots and the run log
            archiveArtifacts artifacts: 'reports/**, automation.log', allowEmptyArchive: true
            publishHTML(target: [
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'Test Report',
                keepAll: true,
                allowMissing: true,
                alwaysLinkToLastBuild: true
            ])
        }
    }
}
