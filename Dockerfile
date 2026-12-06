FROM python:3.12-slim
WORKDIR /app
COPY main.py data.py engine.py features.py council.py gemini_door.py honeypotx.py sandbox_api.py footprint_mask.py ./
COPY tests ./tests
CMD ["python", "main.py", "check"]
