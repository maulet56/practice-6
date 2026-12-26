from dataclasses import dataclass

FIRST_HOUR = 6

@dataclass(frozen=True)
class AppConfig:
    first_hour: int = FIRST_HOUR
    precision: int = 2