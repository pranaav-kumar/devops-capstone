# QUESTION 1:

Epics and user story created with all the priority, status, story point,
acceptance criteria and description:

**/screenshots/image 1 -- Epics and user stories**
![alt text](/screenshots/image.png)

Items added to the sprint and the sprint is started:

**/screenshots/image 2 -- Sprint board**
![alt text](/screenshots/image-1.png)

------------------------------------------------------------------------

# QUESTION2:

## Commands:

``` bash
88 docker --version
89 docker info
90 docker run -d --name web-test -p 8081:80 nginx
91 docker ps
92 docker logs web-test
93 docker exec -it web-test sh
94 docker inspect web-test
95 docker stop web-test
96 docker ps -a
97 docker restart web-test
98 docker stop web-test
99 docker rm web-test
100 docker ps -a
```

## Outputs:

![alt text](/screenshots/image-2.png)

![alt text](/screenshots/image-3.png)

![alt text](/screenshots/image-4.png)

![alt text](/screenshots/image-5.png)

![alt text](/screenshots/image-6.png)

![alt text](/screenshots/image-7.png)

![alt text](/screenshots/image-8.png)

**Explanation:** a docker /screenshots/image is a read only template of a code
whereas a container is a running instance of the /screenshots/image

------------------------------------------------------------------------

# QUESTION 3:

## Commands:

``` bash
102 docker pull python:3.12-slim
103 docker pull nginx:alpine
104 docker pull python:3.12
105 docker /screenshots/images
106 docker /screenshots/image inspect python:3.12-slim --format='{{index .RepoDigests 0}}'
107 DIGEST_REF=$(docker /screenshots/image inspect python:3.12-slim --format='{{index .RepoDigests 0}}')
108 echo "$DIGEST_REF"
109 docker pull "$DIGEST_REF"
```

![alt text](/screenshots/image-9.png)

**Explanation:** the latest tag is not stable as it is the newest
release and can point to different versioins overtime so its unsafe

------------------------------------------------------------------------

# QUESTION 4:

## Commands:

``` bash
111 nano Dockerfile
112 nano .dockerignore
113 docker build -t hello-app:v1 .
114 docker /screenshots/images hello-app
115 docker run -d --name hello-v1 -p 5000:5000 hello-app:v1
116 docker ps
117 curl http://localhost:5000
118 docker stop hello-v1
119 docker rm hello-v1
120 nano app.py
121 docker build -t hello-app:v2 .
122 docker run -d --name hello-v2 -p 5000:5000 hello-app:v2
123 curl http://localhost:5000
124 docker ps
125 docker history hello-app:v2
130 docker login
131 docker tag hello-app:v2 pranaavhermes/hello-app:v2
132 docker push pranaavhermes/hello-app:v2
```

## Dockerfile:

![alt text](/screenshots/image-10.png)

## .dockerignore:

![alt text](/screenshots/image-11.png)

## Outputs:
![alt text](/screenshots/image-12.png)
![alt text](/screenshots/image-13.png)
![alt text](/screenshots/image-14.png)
![alt text](/screenshots/image-15.png)

Docker hub link: https://hub.docker.com/r/pranaavhermes/hello-app

------------------------------------------------------------------------

# QUESTION 5:

## Commands:

``` bash
141 docker volume create hello-data
142 docker volume inspect hello-data
143 docker run -d --name hello-volume -p 5000:5000 -v hello-data:/data hello-app:v2
144 docker ps
145 curl http://localhost:5000
146 docker stop hello-volume
147 docker rm hello-volume
148 docker ps -a
149 docker run -d --name hello-volume-new -p 5000:5000 -v hello-data:/data hello-app:v2
150 curl http://localhost:5000
151 echo "file created" > bind-test.txt
152 docker run --rm -v "$PWD":/workspace -w /workspace python:3.12-slim cat bind-test.txt
153 echo "file updated" > bind-test.txt
154 docker run --rm -v "$PWD":/workspace -w /workspace python:3.12-slim cat bind-test.txt
```

![alt text](/screenshots/image-16.png)

**Answer:** named volume mount is managed by docker and used as a
persistent storage whereas a bind mount just connects a dir from host
machine to container

------------------------------------------------------------------------

# QUESTION 6:

``` bash
159 docker /screenshots/images hello-app
160 docker network create --driver bridge hello-net
161 docker network ls
162 docker run -d --name web1 --network hello-net hello-app:v2
163 docker ps
164 docker run -d --name web2 --network hello-net hello-app:v2
165 docker ps
166 docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
167 docker network inspect hello-net
168 docker rm -f web1 web2
169 docker run -d --name web1 --network bridge hello-app:v2
170 docker run -d --name web2 --network bridge hello-app:v2
171 docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000', timeout=5).read().decode())"
```

## Ip address:

![alt text](/screenshots/image-17.png)

## Outputs:

![alt text](/screenshots/image-18.png)
![alt text](/screenshots/image-19.png)
![alt text](/screenshots/image-20.png)

**Explanation:** it fails as the default Docker bridge network does not
provide automatic DNS resolution between containers by their names.

------------------------------------------------------------------------

# QUESTION 7:

## Commands:

``` bash
174 ls
175 nano .env
176 code .
177 cat docker-compose.yml
178 docker compose config
179 docker compose up -d --build
180 docker compose ps
181 cat .docketignore
182 cat .dockerignore
183 curl http://localhost:5000
184 curl http://localhost:5003
185 curl http://localhost:5000
186 docker compose down
187 docker volume ls
```

## Docker-compose.yml:

![alt text](/screenshots/image-22.png)

## .env:
![alt text](/screenshots/image-23.png)

## Outputs:
![alt text](/screenshots/image-24.png)
![alt text](/screenshots/image-25.png)
![alt text](/screenshots/image-26.png)

------------------------------------------------------------------------

# QUESTION 8:

## Commands:

``` bash
194 minikube start --driver=docker
195 kubectl cluster-info
196 kubectl get nodes
197 kubectl get pods -n kube-system
198 kubectl create namespace capstone
199 kubectl get namespaces
200 kubectl config set-context --current --namespace=capstone
201 docker /screenshots/images hello-app
202 minikube /screenshots/image load hello-app:v2
203 minikube /screenshots/image ls
```

![alt text](/screenshots/image-27.png)
![alt text](/screenshots/image-28.png)
![alt text](/screenshots/image-29.png)

## Explanation:

Api server- acts as the entry point for Kubernetes and processes the API
requests

Scheduler- It assigns newly created pods to different suitable worker
nodes

Etcd- it stores Kubernetes cluster configuration and state data

Kubelet- This ensures that the containers that are specified in pod
definitions are running properly.


------------------------------------------------------------------------

# QUESTION 9:

## Commands:

``` bash
208 code .
209 cat deployment.yaml
210 kubectl apply --dry-run=client -f deployment.yaml
211 kubectl apply -f deployment.yaml
212 kubectl get deployments
213 kubectl get pods -o wide
214 code .
215 kubectl apply -f service.yaml
216 minikube service hello-service -n capstone
217 kubectl scale deployment hello-app --replicas=4
218 kubectl get deployments
219 kubectl get pods
220 kubectl delete pod hello-app-84bbfd79df-jbvnp
221 kubectl get pods
222 nano app.py
223 docker build -t hello-app:v3 .
224 minikube /screenshots/image load hello-app:v3
225 kubectl set /screenshots/image deployment/hello-app hello-app=hello-app:v3
226 kubectl rollout status deployment/hello-app
227 kubectl get pods
228 kubectl rollout history deployment/hello-app
229 kubectl rollout undo deployment/hello-app
230 kubectl rollout status deployment/hello-app
231 kubectl get deployment hello-app -o jsonpath='{.spec.template.spec.containers[0]./screenshots/image}{"\n"}'
```

## Deployment.yaml:

![alt text](/screenshots/image-30.png)

## Service.yaml:

![alt text](/screenshots/image-31.png)

## Outputs:
![alt text](/screenshots/image-32.png)
![alt text](/screenshots/image-33.png)
![alt text](/screenshots/image-34.png)

------------------------------------------------------------------------

# QUESTION 10:

## Commands:

``` bash
236 docker run --rm --entrypoint sh hello-app:v2 -c 'id -g app'
237 nano pvc.yaml
238 kubectl apply -f pvc.yaml
239 kubectl get pvc -n capstone
240 kubectl get pv
241 kubectl get storageclass
242 nano config-message.txt
243 kubectl create configmap hello-config --from-file=config-message.txt -n capstone
244 kubectl get configmap hello-config -n capstone
245 nano deployment.yaml
246 kubectl apply -f deployment.yaml
247 kubectl rollout status deployment/hello-app -n capstone
248 kubectl get pods -n capstone
249 kubectl port-forward service/hello-service 5000:5000 -n capstone
250 kubectl get pods -n capstone
251 kubectl delete pod hello-app-55fffbb6d4-gsl96 -n capstone
252 kubectl get pods -n capstone -w
253 kubectl get pods -n capstone
254 kubectl port-forward service/hello-service 5000:5000 -n capstone
255 kubectl get pods -n capstone
256 *
257 kubectl exec -n capstone hello-app-55fffbb6d4-9fx72 -- cat /config/config-message.txt
258 kubectl get pv,pvc -n capstone
```

## Config-message.txt:

![alt text](/screenshots/image-35.png)

## Pvc.yaml:

![alt text](/screenshots/image-36.png)

## Outputs:

![alt text](/screenshots/image-37.png)
![alt text](/screenshots/image-38.png)
![alt text](/screenshots/image-39.png)

## Explanation:

emptyDir- this is a temporary volume which is deleted when the pod is
removed

PersistentVolumeClaim- this volume persists even after pod deletion

------------------------------------------------------------------------

# QUESTION 11:

``` bash
274 nano inventory.ini
275 ansible -i inventory.ini local -m ping
276 code .
277 cat deploy.yml
278 ansible-playbook -i inventory.ini deploy.yml
279 docker ps
280 curl http://localhost:5002
281 ansible-playbook -i inventory.ini deploy.yml
```

## Deploy.yml:

![alt text](/screenshots/image-40.png)

## Outputs:
![alt text](/screenshots/image-41.png)
![alt text](/screenshots/image-42.png)

------------------------------------------------------------------------

# QUESTION 12:

## Test_app.py:

![alt text](/screenshots/image-43.png)

## Jenkinsfile:

![alt text](/screenshots/image-44.png)

## Outputs:
![alt text](/screenshots/image-45.png)
![alt text](/screenshots//screenshots/image-46.png)
![alt text](/screenshots/image-47.png)
![alt text](/screenshots/image-48.png)
![alt text](/screenshots/image-49.png)

(the code push is done in the vs code gui as i had some issues with
pushing the code in wsl)
