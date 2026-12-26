from models import Route

r_normal = Route("12", ("A", "B", "C"), 15)
assert r_normal.trips_per_hour() == 4

r_edge = Route("12", ("A", "B"), 0)
assert r_edge.trips_per_hour() == 0