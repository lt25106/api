FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y \
  supervisor \
  g++ \
  libssl-dev \
  nodejs \
  npm \
  python3-pip \
  default-jdk-headless \
  golang-go \
  && rm -rf /var/lib/apt/lists/*

RUN pip install --break-system-packages fastapi uvicorn requests

WORKDIR /app
COPY . .
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf

WORKDIR /app/js
RUN npm install

WORKDIR /app/c++
RUN g++ main.cpp -I. -Iasio -lssl -lcrypto -std=c++20 -o server.out

WORKDIR /app/java
RUN javac Main.java

WORKDIR /app/go
RUN go build -o server main.go

WORKDIR /app

EXPOSE 3000 5000 8000 6060 8080 10000

CMD ["supervisord", "-n"]
