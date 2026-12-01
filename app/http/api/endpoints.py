from flask import Flask, json, g, request
from app.kudo.service import Service as Kudo
from app.kudo.schema import GithubRepoSchema
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Login con Okta desactivado: todos los kudos se guardan para un usuario local
USER_ID = 'usuario-local'

@app.route("/", methods=["GET"])
def health():
  return json_response({'status': 'ok'})


@app.route("/kudos", methods=["GET"])
def index():
  return json_response(Kudo(USER_ID).find_all_kudos())


@app.route("/kudos", methods=["POST"])
def create():
  github_repo = GithubRepoSchema().load(json.loads(request.data))

  if github_repo.errors:
    return json_response({'error': github_repo.errors}, 422)

  kudo = Kudo(USER_ID).create_kudo_for(github_repo)
  return json_response(kudo)


@app.route("/kudo/<int:repo_id>", methods=["GET"])
def show(repo_id):
  kudo = Kudo(USER_ID).find_kudo(repo_id)

  if kudo:
    return json_response(kudo)
  else:
    return json_response({'error': 'kudo not found'}, 404)


@app.route("/kudo/<int:repo_id>", methods=["PUT"])
def update(repo_id):
  github_repo = GithubRepoSchema().load(json.loads(request.data))

  if github_repo.errors:
    return json_response({'error': github_repo.errors}, 422)

  kudo_service = Kudo(USER_ID)
  if kudo_service.update_kudo_with(repo_id, github_repo):
    return json_response(github_repo.data)
  else:
    return json_response({'error': 'kudo not found'}, 404)


@app.route("/kudo/<int:repo_id>", methods=["DELETE"])
def delete(repo_id):
  kudo_service = Kudo(USER_ID)
  if kudo_service.delete_kudo_for(repo_id):
    return json_response({})
  else:
    return json_response({'error': 'kudo not found'}, 404)


def json_response(payload, status=200):
  return (json.dumps(payload), status, {'content-type': 'application/json'})
