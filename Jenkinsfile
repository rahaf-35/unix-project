pipeline {
    agent any

    stages {

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t synonyms-app:${BUILD_NUMBER} .'
            }
        }

        stage('Test New Container') {
            steps {
                sh '''
                    docker rm -f synonyms-deploy-check 2>/dev/null || true

                    docker run -d \
                    --name synonyms-deploy-check \
                    -p 5002:5000 \
                    -v /home/student/unix-project/app/database.db:/app/database.db \
                    synonyms-app:${BUILD_NUMBER}

                    sleep 5

                    if ! python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5002/', timeout=5)"; then
                        docker logs synonyms-deploy-check
                        docker rm -f synonyms-deploy-check
                        exit 1
                    fi

                    docker rm -f synonyms-deploy-check
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f synonyms-container-old 2>/dev/null || true

                    docker stop synonyms-container
                    docker rename synonyms-container synonyms-container-old

                    if docker run -d \
                    --name synonyms-container \
                    --restart unless-stopped \
                    -p 5000:5000 \
                    -v /home/student/unix-project/app/database.db:/app/database.db \
                    synonyms-app:${BUILD_NUMBER}; then

                        sleep 5

                        if python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/', timeout=5)"; then
                            echo "Deployment successful!"
                        else
                            docker rm -f synonyms-container || true
                            docker rename synonyms-container-old synonyms-container
                            docker start synonyms-container
                            exit 1
                        fi

                    else
                        docker rename synonyms-container-old synonyms-container
                        docker start synonyms-container
                        exit 1
                    fi
                '''
            }
        }
    }
}
