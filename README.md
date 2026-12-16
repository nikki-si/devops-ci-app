# devops-ci-app

Учебное Flask-приложение с проверками `GET /health` и `GET /`.

CI выполняет Pylint, pytest, сборку и smoke-test контейнера. При push в `main` успешно проверенный ARM64-образ публикуется в `ghcr.io/nikki-si/devops-ci-app` с тегами полного SHA и `latest`.
