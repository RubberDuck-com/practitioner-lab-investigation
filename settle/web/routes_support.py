from .http import Response
from .notes import notes_for
from .timeline import Timeline


def order_page(params, roles) -> Response:
    order_id = params["order_id"]
    timeline = Timeline.default()
    return Response(200, {"order_id": order_id, "timeline": timeline.for_order(order_id, roles)})


def order_notes(params, roles) -> Response:
    return Response(200, {"order_id": params["order_id"], "notes": notes_for(params["order_id"])})


def register(router) -> None:
    router.add("GET", "/support/orders/{order_id}", order_page, permission="orders.read")
    router.add("GET", "/support/orders/{order_id}/notes", order_notes, permission="notes.read")
