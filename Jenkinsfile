pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t restaurant-app ./app'
            }
        }

        stage('Deploy') {
            steps {
                // TODO 1: Remove old container
                sh 'docker rm -f restaurant-app || true'

                // TODO 2: Run new container
                sh 'docker run -d --name restaurant-app -p 8081:80 restaurant-app'
            }
        }
    }
}
