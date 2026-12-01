import axios from 'axios';

const BASE_URI = process.env.REACT_APP_API_URL || 'http://localhost:4433';

const client = axios.create({
  baseURL: BASE_URI,
  json: true
});

class APIClient {
  createKudo(repo) {
    return this.perform('post', '/kudos', repo);
  }

  deleteKudo(repo) {
    return this.perform('delete', `/kudo/${repo.id}`);
  }

  getKudos() {
    return this.perform('get', '/kudos');
  }

  async perform (method, resource, data) {
    return client({
      method,
      url: resource,
      data
    }).then(resp => {
      return resp.data ? resp.data : [];
    })
  }
}

export default APIClient;
