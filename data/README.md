## Info

The database is set up the first time the services are started with docker compose. The contents are stored in a volume called docker_postgres_data. This means when the services are stopped and then started again the contents of the databasse remains the same.


## Files in data folder

The .sql files inside this folder are run when the database is created by docker. The files are run in ABC order. That is why the filenames should start with 01, 02, ... to make sure they are run in the right order.

The ideal order of files:
1. create tables
2. add example data for development or demo
3. add indexes to speed up queries


## Add new changes to the database

The contents of the database is stored in the docker_postgres_data volume to keep values between sessions. Because of this when the app is restarted the changes in data folder are not automatically added. To change it stop the app if running, delete the database volume and start the app again.

Reload database with changes:
```
bash start.sh down
docker volume rm docker_postgres_data
bash start.sh dev
```
