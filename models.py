from dataclasses import dataclass

@dataclass(frozen=True)
class Route:
    number: str
    stops: tuple[str, ...]
    interval: int

    def trips_per_hour(self) -> int:
        if self.interval <= 0:
            return 0
        return 60 // self.interval

    def __str__(self) -> str:
        return f"Route({self.number}, stops={len(self.stops)}, interval={self.interval})"