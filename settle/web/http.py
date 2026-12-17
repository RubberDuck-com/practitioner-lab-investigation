from dataclasses import dataclass, field


@dataclass
class Response:
    status: int
    body: dict = field(default_factory=dict)


def forbidden() -> Response:
    return Response(403, {"error": "forbidden"})


def not_found() -> Response:
    return Response(404, {"error": "not found"})
