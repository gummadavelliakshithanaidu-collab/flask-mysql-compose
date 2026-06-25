# Flask-MySQL Application using Docker Compose

## Purpose

This project demonstrates how to deploy a multi-container application using Docker Compose. It consists of a Flask web application and a MySQL database running in separate containers that communicate over Docker's internal network.

## Technologies Used

* Python
* Flask
* MySQL
* Docker
* Docker Compose

## Features

* Multi-container application deployment
* Flask application connected to MySQL database
* Docker Compose for container orchestration
* Automatic service communication through Docker networking
* Persistent MySQL data using Docker Volumes
* Easy deployment with a single Docker Compose command

## Project Files

```text
app.py
requirements.txt
Dockerfile
docker-compose.yml
```

## File Overview

### app.py

Contains the Flask web application and establishes a connection with the MySQL database.

### requirements.txt

Lists the Python packages required by the Flask application.

### Dockerfile

Builds the Docker image for the Flask application by installing dependencies and running the application.

### docker-compose.yml

Defines and manages the Flask and MySQL containers, configures networking, environment variables, and persistent storage using Docker Volumes.

## Architecture

```text
Flask Container
       │
       ▼
MySQL Container
       │
       ▼
Docker Volume
```

## How to Run

### Build and start the containers

```bash
docker-compose up -d
```

### Check running containers

```bash
docker ps
```

### Stop the application

```bash
docker-compose down
```

## Expected Output

* Flask application runs successfully inside a Docker container.
* MySQL database runs in a separate container.
* Flask connects to the MySQL database through Docker Compose networking.
* Database data remains persistent using Docker Volumes.

## Learning Outcomes

* Building Docker images for Python applications
* Deploying multi-container applications
* Understanding Docker Compose
* Container-to-container communication
* Using Docker Volumes for persistent storage
* Managing application and database services together
