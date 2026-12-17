import re
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional

from .auth import allowed
from .http import Response, forbidden, not_found

Handler = Callable[[Dict[str, str], list], Response]


@dataclass(frozen=True)
class Route:
    method: str
    pattern: str
    permission: str


def _match(pattern: str, path: str) -> Optional[Dict[str, str]]:
    regex = "^" + re.sub(r"\{(\w+)\}", r"(?P<\1>[^/]+)", pattern) + "$"
    found = re.match(regex, path)
    return found.groupdict() if found else None


class Router:
    def __init__(self) -> None:
        self.routes: List[Route] = []
        self.handlers: Dict[Route, Handler] = {}

    def add(self, method: str, pattern: str, handler: Handler, permission: str) -> None:
        route = Route(method, pattern, permission)
        self.routes.append(route)
        self.handlers[route] = handler

    def dispatch(self, method: str, path: str, roles) -> Response:
        for route in self.routes:
            params = _match(route.pattern, path)
            if route.method != method or params is None:
                continue
            if not allowed(roles, route.permission):
                return forbidden()
            handler = self.handlers[route]
            return handler(params, list(roles))
        return not_found()
