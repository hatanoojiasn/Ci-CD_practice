
FROM python:3.12-slim
WORKDIR /work
COPY python/requirements.txt python/dev-requirements.txt ./python/
RUN pip install -r python/requirements.txt -r python/dev-requirements.txt
COPY . .
CMD ["pytest","-q"]
