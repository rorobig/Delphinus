# Delphinus k8s operator for oracle apps deployments

## Setup kind cluster
```
brew install kind
kind create cluster --name dev
kubectl cluster-info --context kind-dev
```
## Delete cluster

`kind delete cluster --name dev`

## Run it
```
pipenv shell
pipenv shell
pipenv run kopf run oracle_operator/main.py
```
