# Project 2-2: Group 12 

This project contains the implementation for Project 2-2 created by group 12. The implementation is a webshop interface with behavioral biometrics collection and adaptive MFA. The proposal title for the project: Cross-Device Behavioral Biometrics for Contextual Multi-Factor Authentication.


# Repository description

The repository is designed as a monorepo and it includes each component to run the application.

### Web application

The web application built with HTML, CSS and the keyboard biometrics data being tracked by JavaScript.

Implemented in the web folder.

### Backend API

The backend API used for authentication, biometrics feature extraction, modeling and risk score calculation is implemented using Python.

Implemented in the backend folder.
- `backend/app`: API endpoints using FastAPI
- `backend/db`: database models using SQLAlchemy
- `backend/biometrics_modeling`: biometrics feature extraction and modeling logic (not yet included)
- `backend/risk_scoring`: risk scoring calculation logic (not yet included)

### Additional folders

- data: PostgreSQL database setup
- docker: docker compose implementation
- experiments: additional code for the report (not yet included)
- docs: extra README files

More details about the architecture plan in docs/architecture.md.

# Usage

The components are started using docker compose. A demo environment setup is configured in `docker/.env` so no set up is needed. For ease of use the main commands are implemented in `start.sh`. To start the application first install docker and then run the following commands:

### Development mode:

When using this mode all services reload when they are changed.

```
bash start.sh dev
```

### Production mode:
```
bash start.sh run
```

### Monitoring:
Follow logs from the services:
```
bash start.sh logs
```

Check status of services:
```
bash start.sh status
```

### Stop everything:
```
bash start.sh down
```

### Services available at:

| Service         | URL                         | Description              |
| --------------- | --------------------------- | ------------------------ |
| Web Frontend    | http://localhost            | Web interface main page  |
| FastAPI Swagger | http://localhost:8000/docs  | Interactive API docs     |


# Project status

The project currently contains the prototype implementation. This includes:
- a horizontal prototype: web interface of the main pages of the application (`web/*.html, web/*.css`)
- vertical prototype: data collection using JavaScript (`web/js`), API endpoints to store the collected data (`backend/app, backend/db`) and database table setup for the features (`data`)
