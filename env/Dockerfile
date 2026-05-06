FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r backend/requirements.txt
EXPOSE 8000
CMD ["python", "backend/main.py"]
