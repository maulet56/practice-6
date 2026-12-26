from config import AppConfig
from models import Route

def main() -> None:
    config = AppConfig()
    route = Route(number="12", stops=("A", "B", "C"), interval=15)
    print(config.first_hour, route)

if __name__ == "__main__":
    main()