pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/pip install pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/pytest -v
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    mkdir -p "$WORKSPACE/jenkins-data"

                    if [ -f "$WORKSPACE/app.pid" ]; then
                        kill "$(cat "$WORKSPACE/app.pid")" 2>/dev/null || true
                        rm -f "$WORKSPACE/app.pid"
                    fi

                    nohup env \
                        DATA_DIR="$WORKSPACE/jenkins-data" \
                        JENKINS_NODE_COOKIE=dontKillMe \
                        "$WORKSPACE/.venv/bin/flask" \
                        --app app run --host=0.0.0.0 --port=5001 \
                        > "$WORKSPACE/app.log" 2>&1 &

                    echo $! > "$WORKSPACE/app.pid"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        if curl --fail http://localhost:5001/; then
                            break
                        fi
                        sleep 2
                    done

                    curl --fail http://localhost:5001/

                    echo "$BUILD_NUMBER" > version.txt
                '''

                archiveArtifacts artifacts: 'app.py,requirements.txt,test_app.py,Jenkinsfile,version.txt',
                                 fingerprint: true
            }
        }
    }
}