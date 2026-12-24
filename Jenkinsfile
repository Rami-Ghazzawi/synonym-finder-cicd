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
                // Remove old container
                sh 'docker rm -f restaurant-app || true'
                // Run new container
                sh 'docker run -d --name restaurant-app --network synonym-network -p 8081:80 restaurant-app'
            }
        }
    }
}
