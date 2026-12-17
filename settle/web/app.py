"""Building and serving the back office.

handle(method, path, roles) is the interface the release checks use.
"""
from .. import config
from . import routes_directory, routes_exports, routes_reports, routes_support
from .http import Response
from .router import Router

_apps = {}


def build_app(deployment: str = config.DEPLOYMENT) -> Router:
    router = Router()
    routes_exports.register(router)
    routes_support.register(router)
    routes_reports.register(router, deployment)
    routes_directory.register(router)
    return router


def handle(method: str, path: str, roles) -> Response:
    if config.DEPLOYMENT not in _apps:
        _apps[config.DEPLOYMENT] = build_app(config.DEPLOYMENT)
    return _apps[config.DEPLOYMENT].dispatch(method, path, roles)
