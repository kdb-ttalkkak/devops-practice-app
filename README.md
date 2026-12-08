# 오늘의 영업 한마디

접속할 때마다 다섯 문장 중 하나를 보여주는 Flask 연습용 웹앱입니다.

## 로컬 실행

Python 3.12에서 다음 명령을 실행합니다.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
APP_VERSION=v1 python app.py
```

브라우저에서 `http://localhost:8080`을 엽니다. `APP_VERSION`을 설정하지 않으면 `v1`이 표시됩니다.

- `/`: 영업 한마디와 버전 표시
- `/health`: `{"status":"ok"}` 반환
- `/version`: `{"version":"v1"}` 형식으로 현재 버전 반환

테스트는 `python -m pytest`로 실행합니다.

## Docker

```sh
docker build -t devops-practice-app .
docker run --rm -p 8080:8080 -e APP_VERSION=v1 devops-practice-app
```

## Kubernetes

```sh
kubectl apply -f k8s/
kubectl port-forward service/devops-practice-app 8080:80
```

Deployment의 `APP_VERSION` 값을 변경해 표시할 버전을 설정할 수 있습니다. 매니페스트는 GHCR 이미지를 사용하며, 비공개 패키지라면 클러스터에 이미지 가져오기 인증 설정이 필요합니다.

## GitHub Actions

`main` 브랜치에 push하면 테스트 후 이미지를 빌드하여 GHCR에 `latest`와 `sha-`로 시작하는 7자리 커밋 해시 태그로 게시합니다. 워크플로에는 패키지 쓰기 권한이 필요합니다.
