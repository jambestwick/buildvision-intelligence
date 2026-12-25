FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -e '.[ui,bim]'
EXPOSE 8501
CMD ["streamlit","run","src/buildvision/dashboard.py","--server.address=0.0.0.0"]
