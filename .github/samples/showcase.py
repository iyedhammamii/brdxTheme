from functools import cache


@cache
def find_route(
    roads: tuple, start: str, goal: str, strict: bool = False
) -> list[str] | None:
    """Find a route on a one-way map with no loops."""
    if start == goal:
        return [goal]

    # Try each road until one reaches the goal
    for origin, target in roads:
        if origin != start:
            continue

        route = find_route(roads, target, goal)
        if route is not None:
            return [start, *route]

    if strict:
        raise LookupError(f"No route to {goal}")

    return None
