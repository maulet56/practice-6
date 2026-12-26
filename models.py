from dataclasses import dataclass

@dataclass(frozen=True)
class Route:
    number: str
    stops: tuple[str, ...]
    interval: int

    def __str__(self) -> str:
        return f"Route({self.number}, stops={len(self.stops)}, interval={self.interval})"