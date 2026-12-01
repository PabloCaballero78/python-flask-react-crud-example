import React, { Component } from 'react';
import { Switch, Route, Redirect } from 'react-router-dom'

import Home from '../Home'

// Login con Okta desactivado: la app entra directo al inicio
class Main extends Component {
  render() {
    return (
      <Switch>
        <Route exact path="/" component={Home} />
        <Route path="/home" component={Home} />
        <Redirect to="/" />
      </Switch>
    );
  }
}

export default Main;
