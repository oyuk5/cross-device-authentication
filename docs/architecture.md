# Architecture plan:

## High level view:
```
project root/
├── backend/        Python code for the backend API
├── data/           Files to set up the PostgreSQL database
├── docker/         Files to start the services using docker compose
├── docs/           Useful information, additional documentation
├── experiments/    Files used to run experiments for the report
├── web/            HTML, JavaScript code for the webshop interface
├── start.sh        File to start the app using docker compose, usage description in README.md
├── README.md       Read me file about usage, main information
└── .gitignore      Gitignore file
```

## Backend API
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py             Set up FastAPI, file to run to start API
│   ├── schemas/            Pydantic models to represent API inputs and outputs
│   └── routers/            Creating API endpoints
|       ├── auth.py         Endpoints for login, register
|       ├── mfa.py          Endpoints for MFA
|       ├── webshop.py      Endpoints for webshop (loading products, product info)
|       └── biometrics.py   Save biometrics data
├── authentication/         Authentication logic implementation
│   ├── __init__.py
│   ├── login.py            Verify username and password
│   ├── register.py         Create new user 
|   ├── hash.py             Password hashing      
│   └── mfa.py              MFA logic
├── biometrics_modeling/    Biometrics modeling logic
│   ├── __init__.py
│   ├── features.py         Extract features from collected data
│   └── model.py            Create biometrics model
├── risk_scoring/           Risk scoring logic
│   ├── __init__.py
│   └── score.py            Calculate risk score
├── db/
│   ├── __init__.py
│   ├── connection.py       Connect to database
│   └── ...                 Create DB models, implement queries
├── tests/
│   ├── test_auth.py        Test authentication router endpoints
│   ├── test_mfa.py         Test mfa router endpoints
│   ├── test_webshop.py     Test webshop router endpoints
│   ├── test_biometrics.py  Test biometrics router endpoints
|   └── ...
└── requirements.txt
```

## Webshop Interface
```
web/
├── index.html          Catalogue page, show products, filter and search
├── product.html        Show the details for 1 product
├── login.html          Login page, type username and password
├── register.html       Create new user - username, password, set up MFA
├── mfa.html            MFA page after login attempt
├── home.html           Page after login, probably shows biometrics modeling and risk scoring result for the current attempt
├── ...                 HTML for maybe: login history, update MFA for user, data browser, biometrics testing, demo to show fixed scenarios
├── css/
│   ├── base.css        Base CSS: font, look of buttons, ...
│   ├── layout.css      CSS for setting up the layout of the interface
│   └── ...             CSS files should ideally be seperated by functionality so it is easy to review, update
├── js/
│   ├── biometrics.js   Keystroke, mouse capture
│   ├── signals.js      Traditional signal collection: timestamp, device, ...
|   ├── api.js          Send API calls to backend
|   ├── auth.js         Session, token management
│   └── ...             Other functionality if needed
└── assets/
    └── ...             Favico, images, ...
```

## Database files
```
data/
├── 01_create_tables.sql    Create tables for the backend database
├── 02_insert_data.sql      Set up example data
├── 03_set_up_indexes.sql   Set up indexes to speed up queries
└── ...                     SQL files should be seperated by functionality, start with 01, 02, ... in run order
```

## Docker
```
docker/
├── docker-compose.yml          Build setting for starting services in production mode
├── docker-compose.dev.yml      Build settings for starting services in dev more, with reload
├── .env                        Environment variables needed for services
├── Dockerfile.backend          Dockerfile for API backend
├── Dockerfile.web              Dockerfile for web interface
└── nginx.conf                  NGINX configuration for web
```
