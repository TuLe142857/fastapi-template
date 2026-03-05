# Introduction
- A simple, lightweight setup for FastAPI projects focused on simplicity and speed.
- For a more comprehensive setup including integrated CI/CD, frontend, and advanced database migrations, refer to the official [`full-stack-fastapi-template`](https://github.com/fastapi/full-stack-fastapi-template.git).

## Requirements
> - `Docker & Docker Compose`
> - `uv`: Modern Python package manager
> - `make`: GNU Make

>[!NOTE] While make is optional, it is highly recommended to simplify long commands into short, readable aliases.

## References
> - `FastAPI` docs: https://fastapi.tiangolo.com/reference/
> - `uv` docs: https://docs.astral.sh/uv/

# Note
- All the command run with `make` has default option `target=dev` for development enviroment
- To run command for production environment, add option `target=prod` to command

Example:

- For development:
``` shell
make build
# or 
make build target=dev
```
- For production
``` shell
make build target=prod
```

# Development

## Start Development Environment

To start the Development environment with **hot-reload** enabled, run:

``` shell
make build
```

Alternatively, without using `make`:

``` shell
docker compose \
-f docker-compose.yml -f docker-compose-dev.yml \
--env-file .env.dev \
up -d --build
```

## Enable Docker Watch

To enable `docker watch` option(sync/rebuild on source code or config changes), run:

``` shell
make watch
```

Alternatively, without using `make`:

``` shell
docker compose \
-f docker-compose.yml -f docker-compose-dev.yml \
--env-file .env.dev \
watch
```

> [!NOTE]
> - `make build` make dev uses the `fastapi --reload` command, which reloads the server whenever it detects a change in the Python source code.
> - `make watch` triggers Docker to rebuild or sync based on the develop configuration in `docker-compose<>.yml`, such as:
> ``` docker
> services:
>   backend:
>     ....
>     develop:
>       # rebuild backend service when change .env file
>       - action: rebuild
>         path: ./.env
> ```

## Stop Development Environment

To stop Development environment, run:

``` shell
make down
```

Alternatively, without using `make`:

``` shell
docker compose \
-f docker-compose.yml -f docker-compose-dev.yml \
--env-file .env.dev \
down
```

## Access Container Terminal

To access a specific service's terminal, run:

``` shell
make enter <service=service_name> name> [command=cmd]
# service: service name
# comand: command to run in container(default=bash)
```

``` shell
make enter service
```

Some service has prebuild command:
``` shell
make enter-backend
make enter-db
make enter-redis
```


# Testing
> - Testing use the same environment as Development.
> - Some unit tests override settings to use different dependencies (using SQLite in-memory instead of MySQL or using mock services, etc.). 

To run tests, ensure the development environment is built (`make dev`), then run:

``` shell
make test
```

Alternatively, without using `make`:

``` shell
docker compose \
-f docker-compose.yml -f docker-compose-dev.yml \
--env-file .env.dev \
exec -it backend pytest
```

# Production
> [!NOTE]  
> ***THIS IS NOT PRODUCTON READY! 😅***
> - This project lacks a full production configuration (e.g., no CI/CD for deployment).
> - The production config provided is intended to demonstrate a minimal Docker image size (removing dev-dependencies, disabling hot-reload, etc.).  
> - For professional production setups, see [`full-stack-fastapi-template`](https://github.com/fastapi/full-stack-fastapi-template.git)

## Start

To start the production environment, run:

``` shell
make build target=prod
```

Alternatively, without using `make`:

``` shell
docker compose \
-f docker-compose.yml -f docker-compose-prod.yml \
--env-file .env.prod \
up -d --build
```

## Stop

To shutdown project, run:
``` shell
make down target=prod
```

Alternatively, without using `make`:

``` shell
docker compose \
-f docker-compose.yml -f docker-compose-prod.yml \
--env-file .env.prod \
down
```