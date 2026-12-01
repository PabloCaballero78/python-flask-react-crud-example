# Despliegue con Docker y CI/CD (Flask + MongoDB + React (Okta))

## Servicios (docker compose)

| Servicio | URL local |
|---|---|
| Frontend (React + Nginx) | http://localhost:8090 |
| Backend (Flask) | http://localhost:4433 |
| MongoDB | interno (red de Docker) |

Levantar manualmente:

```bash
docker compose up -d --build
docker compose ps
docker compose down        # detener
```

### Sin login

El inicio de sesión con Okta del proyecto original está desactivado: la app abre directo en
http://localhost:8090 y los kudos se guardan en MongoDB para un usuario local.

## Pipeline (GitHub Actions + runner local)

El workflow `.github/workflows/deploy.yml` se ejecuta **en cada push (commit) a cualquier rama** y también manualmente
(*Actions → Run workflow*). Corre en un runner **self-hosted** instalado en tu máquina, que construye las imágenes y
ejecuta `docker compose up -d --build` localmente.

### Registrar el runner local (una vez por repositorio)

Requisitos: Docker Desktop encendido y `docker compose` disponible en la terminal.

1. En GitHub: **Settings → Actions → Runners → New self-hosted runner** y elige tu sistema operativo.
2. Copia y ejecuta los comandos que muestra GitHub (descargar, `config.cmd`/`config.sh` con el token que te da esa página).
   Usa una carpeta distinta por repositorio, por ejemplo `C:\actions-runners\python-flask-react-crud-example`.
3. Inicia el runner con `run.cmd` (Windows) o `./run.sh` (Linux/macOS), o instálalo como servicio.
4. Haz un commit y revisa la pestaña **Actions**: el job `deploy` debe quedar en verde y los contenedores corriendo.

> En Windows, si el runner corre como servicio, la cuenta del servicio necesita acceso a Docker Desktop
> (agrégala al grupo `docker-users`) o ejecuta el runner con `run.cmd` desde tu usuario.
