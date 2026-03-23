# Running the app

## Development mode:

When using this mode all services reload when they are changed.

```
bash start.sh dev
```

## Production mode:
```
bash start.sh run
```

## Monitoring:
Follow logs from the services:
```
bash start.sh logs
```

Check status of services:
```
bash start.sh status
```

## Stop everything:
```
bash start.sh down
```


# Services available at:

| Service         | URL                         | Description              |
| --------------- | --------------------------- | ------------------------ |
| Web Frontend    | http://localhost            | Web interface main page  |
| FastAPI Swagger | http://localhost:8000/docs  | Interactive API docs     |