import os
import random

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

MESSAGES = (
    "고객의 이야기를 먼저 듣는 것에서 좋은 영업이 시작됩니다.",
    "작은 약속을 지키는 일이 큰 신뢰를 만듭니다.",
    "오늘의 한 걸음이 내일의 기회가 됩니다.",
    "거절은 더 나은 질문을 찾을 기회입니다.",
    "진심 어린 관심은 오래가는 관계를 만듭니다.",
)


@app.get("/")
def index():
    return render_template_string(
        """<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>오늘의 영업 한마디</title>
  <style>
    body { min-height: 100vh; margin: 0; display: flex; flex-direction: column; font-family: sans-serif; background: #f6f8fb; color: #243047; }
    main { flex: 1; display: grid; place-content: center; text-align: center; padding: 2rem; }
    h1 { font-size: 2rem; }
    p { font-size: 1.2rem; line-height: 1.6; }
    footer { padding: 1rem; text-align: center; color: #667085; }
  </style>
</head>
<body>
  <main><h1>오늘의 영업 한마디</h1><p>{{ message }}</p></main>
  <footer>버전: {{ version }}</footer>
</body>
</html>""",
        message=random.choice(MESSAGES),
        version=os.getenv("APP_VERSION", "v1"),
    )


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/version")
def version():
    return jsonify(version=os.getenv("APP_VERSION", "v1"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
