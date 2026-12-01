FROM python:3.8-slim
WORKDIR /srv
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/srv
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY client_secrets.json ./
COPY app ./app
ENV FLASK_APP=/srv/app/http/api/endpoints.py
EXPOSE 4433
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0", "--port=4433"]
