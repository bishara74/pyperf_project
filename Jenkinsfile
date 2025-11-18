pipeline {
    
    agent {
        
        docker {
            image 'python:3.10-slim'
            args '-u root' 
        }
    }
    
    stages {
        
        stage('Install Build Tools') {
            steps {
                sh 'apt-get update'
                sh 'apt-get install -y build-essential cmake'
                sh 'pip install pybind11'
            }
        }
        
       
        stage('Build C++ Core') {
            steps {
                echo 'Building C++ library with cmake...'
                dir('core/build') {
                    
                    sh 'cmake -Dpybind11_DIR=$(python3 -m pybind11 --cmakedir) ..'
                    sh 'make'
                }
            }
        }
        
       
        stage('Install Python Deps & Run Tests') {
            steps {
                echo 'Installing API requirements and running pytest...'
                
               
                sh 'cp core/build/pyperf_core.*.so .'
                
                
                sh 'pip install -r api/requirements.txt'
                
                
                sh 'python3 -m pytest'
            }
        }
    }
}