FROM golang:1.21-alpine AS builder

WORKDIR /app

COPY go.mod ./
# COPY go.sum ./
# RUN go mod download

COPY *.go ./

RUN go build -o /alert-service

FROM alpine:latest

WORKDIR /

COPY --from=builder /alert-service /alert-service

EXPOSE 8080

CMD ["/alert-service"]
