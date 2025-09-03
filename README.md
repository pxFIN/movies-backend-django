# movies Django Backend

Movies example project based on Django v5.2 LTS branch (supported until April/2028) and PostgreSQL


## Requirements
- PostgreSQL 14
- Python 3.10+
- Docker

## Setup
### Pull latest PostgreSQL docker image

    docker pull postgres:14

### Run PostgreSQL

    docker run --name movies-postgres -e POSTGRES_USER=movieuser -e POSTGRES_PASSWORD=moviepassword -e POSTGRES_DB=moviesdatabase -p 5432:5432 -d postgres:14


### Setup and activate virtual environment

#### Create virtual environment

    python3 -m venv venv


#### Activate virtual environment

Windows:

    .\venv\Scripts\activate

Linux/Mac:

    source venv/bin/activate

### Install packages
    pip install -r requirements.txt

## Usage

### Create migrations and apply changes to database
    python3 manage.py makemigrations
    python3 manage.py migrate


### Run the app (localhost:8000)
    python3 manage.py runserver 

### Create superuser (for Admin)
    python3 manage.py createsuperuser

### Flush (erase data) existing database
    python3 manage.py flush

### Admin GUI
###
    localhost:8000/admin

## API Documentation
### Swagger
    localhost:8000/docs
### ReDoc
    localhost:8000/redoc