from .http import Response

STAFF = [
    {"name": "Ana", "team": "accounting"},
    {"name": "Bo", "team": "support"},
    {"name": "Cy", "team": "finance"},
]


def directory(params, roles) -> Response:
    return Response(200, {"staff": STAFF})


def register(router) -> None:
    router.add("GET", "/directory", directory, permission="directory.read")
