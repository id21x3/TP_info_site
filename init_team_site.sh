#!/usr/bin/env bash
set -euo pipefail

mkdir -p templates \
         static/css \
         static/js \
         static/img \
         data/pdfs \
         tests

touch app.py \
      config.py \
      requirements.txt \
      README.md \
      .gitignore \
      .gitlab-ci.yml

touch templates/base.html \
      templates/index.html \
      templates/progress.html

touch static/css/style.css \
      static/js/main.js \
      static/img/logo.png

touch data/.gitkeep \
      data/pdfs/.gitkeep \
      tests/.gitkeep

echo "Готово. Каркас создан в: $(pwd)"
