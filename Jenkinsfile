
pipeline {
    agent any

    environment {
        DOCKERHUB_REPO = 'basmala04/my-app'
    }

    stages {

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker Image and Installing Requirements'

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

        stage('Run Python Application') {
            steps {
                echo 'Starting Python Application'

                sh '''
                    docker rm -f hello-python-app || true

                    docker run -d \
                    --name hello-python-app \
                    --restart unless-stopped \
                    -p 5000:5000 \
                    $DOCKERHUB_REPO:latest
                '''
            }
        }

    }
}
