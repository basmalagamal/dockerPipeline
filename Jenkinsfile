
pipeline {
    agent any

    environment {
        DOCKERHUB_REPO = 'basmala04/my-nginx-app'
    }

    stages {

        stage('Build Docker Image') {
            steps {
                echo 'Building Nginx Docker Image'

                sh '''
                    docker build \
                    -t $DOCKERHUB_REPO:$BUILD_NUMBER \
                    -t $DOCKERHUB_REPO:latest .
                '''
            }
        }

        stage('Push Image to Docker Hub') {
            steps {
                echo 'Pushing Image to Docker Hub'

                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_TOKEN" | docker login \
                        -u "$DOCKER_USER" --password-stdin

                        docker push $DOCKERHUB_REPO:$BUILD_NUMBER

                        docker push $DOCKERHUB_REPO:latest

                        docker logout
                    '''
                }
            }
        }

        stage('Run Nginx Application') {
            steps {
                echo 'Starting Nginx Application'

                sh '''
                    docker rm -f nginx-app || true

                    docker run -d \
                    --name nginx-app \
                    --restart unless-stopped \
                    -p 5002:80 \
                    $DOCKERHUB_REPO:latest
                '''
            }
        }
    }
}
