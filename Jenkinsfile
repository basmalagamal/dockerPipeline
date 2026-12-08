
pipeline {
    agent any

    environment {
        DOCKERHUB_REPO = 'basmala04/my-node-app'
    }

    stages {

        stage('Build Docker Image') {
            steps {
                echo 'Building Node.js Docker Image'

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
                        credentialsId: 'dockerhub-credentials',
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

        stage('Run Node.js Application') {
            steps {
                echo 'Starting Node.js Application'

                sh '''
                    docker rm -f node-app || true

                    docker run -d \
                    --name node-app \
                    --restart unless-stopped \
                    -p 5001:5000 \
                    $DOCKERHUB_REPO:latest
                '''
            }
        }
    }
}
