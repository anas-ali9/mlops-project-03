pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps {
        echo 'Checking out repository...'
      }
    }
    stage('Train & Register') {
      steps {
        echo 'Run Kubeflow pipeline compilation/execution and MLflow Staging -> Production promotion'
      }
    }
    stage('Deploy to K8s') {
      steps {
        echo 'Apply K8s manifests (3-5 replicas) and Nginx load balancer'
      }
    }
  }
}
