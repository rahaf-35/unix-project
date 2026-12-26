pipeline {
    agent any

    stages {

        stage('Compile Python') {
            steps {
                sh 'python3 -m py_compile app/app.py app/database.py'
            }
        }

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
                        echo "Homepage test failed!"
                        docker logs synonyms-deploy-check
                        docker rm -f synonyms-deploy-check
                        exit 1
                    fi

                    echo "Homepage test passed!"

                    if ! python3 -c "
import urllib.request
import urllib.parse

data = urllib.parse.urlencode({'word': 'Happy'}).encode()
req = urllib.request.Request('http://127.0.0.1:5002/', data=data)
response = urllib.request.urlopen(req, timeout=5)
page = response.read().decode()

if 'Joyful, Glad, Cheerful' not in page:
    raise SystemExit('Search test failed!')

print('Search test passed!')
"; then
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

                    OLD_CONTAINER=0

                    if docker inspect synonyms-container >/dev/null 2>&1; then
                        docker stop synonyms-container || true
                        docker rename synonyms-container synonyms-container-old
                        OLD_CONTAINER=1
                    fi

                    if docker run -d \
                    --name synonyms-container \
                    --restart unless-stopped \
                    -p 5000:5000 \
                    -v /home/student/unix-project/app/database.db:/app/database.db \
                    synonyms-app:${BUILD_NUMBER}; then

                        sleep 5

                        if python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/', timeout=5)"; then
                            echo "Deployment successful!"

                            if [ "$OLD_CONTAINER" -eq 1 ]; then
                                docker rm -f synonyms-container-old
                            fi

                        else
                            echo "Deployment health check failed!"
                            docker logs synonyms-container
                            docker rm -f synonyms-container || true

                            if [ "$OLD_CONTAINER" -eq 1 ]; then
                                docker rename synonyms-container-old synonyms-container
                                docker start synonyms-container
                            fi

                            exit 1
                        fi

                    else
                        echo "Docker deployment failed!"

                        if [ "$OLD_CONTAINER" -eq 1 ]; then
                            docker rename synonyms-container-old synonyms-container
                            docker start synonyms-container
                        fi

                        exit 1
                    fi
                '''
            }
        }
    }
}
