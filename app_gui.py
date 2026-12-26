import tkinter as tk
from tkinter import ttk
from config import AppConfig
from models import Route

class CityBusApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("City Bus — Route Planner")
        self.geometry("640x420")
        self.minsize(560, 380)
        self.config_data = AppConfig()
        self.routes: list[Route] = [
            Route("12", ("Вокзал", "Центр", "Парк"), 15),
            Route("24", ("Университет", "Площадь", "Арена"), 10),
            Route("45", ("Микрорайон", "Рынок", "Больница"), 20),
        ]
        self._build_style()
        self._build_ui()
        self._refresh_table()

    def _build_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        self.configure(bg="#f3f5f8")
        style.configure("Header.TFrame", background="#1f3a52")
        style.configure("HeaderTitle.TLabel", background="#1f3a52", foreground="#ffffff", font=("Segoe UI", 14, "bold"))
        style.configure("HeaderSub.TLabel", background="#1f3a52", foreground="#cbd8e6", font=("Segoe UI", 9))
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("TLabel", background="#ffffff", foreground="#1f2937", font=("Segoe UI", 10))
        style.configure("Accent.TButton", background="#1f3a52", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=(12, 6))
        style.map("Accent.TButton", background=[("active", "#16293b")])
        style.configure("TButton", font=("Segoe UI", 10), padding=(10, 6))
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=28, fieldbackground="#ffffff")
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#e6ecf2", foreground="#1f2937")

    def _build_ui(self) -> None:
        header = ttk.Frame(self, style="Header.TFrame", padding=(18, 12))
        header.pack(fill="x")
        ttk.Label(header, text="Қалалық автобус бағыттары", style="HeaderTitle.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text=f"Басталу уақыты: {self.config_data.first_hour:02d}:00 · Сағаттағы рейс есебі",
            style="HeaderSub.TLabel",
        ).pack(anchor="w", pady=(2, 0))

        body = ttk.Frame(self, padding=16, style="Card.TFrame")
        body.pack(fill="both", expand=True)

        form = ttk.Frame(body, style="Card.TFrame")
        form.pack(fill="x", pady=(0, 12))

        ttk.Label(form, text="Маршрут:").grid(row=0, column=0, padx=(0, 6), sticky="w")
        self.number_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.number_var, width=10).grid(row=0, column=1, padx=(0, 12))

        ttk.Label(form, text="Аялдамалар:").grid(row=0, column=2, padx=(0, 6), sticky="w")
        self.stops_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.stops_var, width=28).grid(row=0, column=3, padx=(0, 12))

        ttk.Label(form, text="Интервал (мин):").grid(row=0, column=4, padx=(0, 6), sticky="w")
        self.interval_var = tk.StringVar(value="15")
        ttk.Entry(form, textvariable=self.interval_var, width=8).grid(row=0, column=5, padx=(0, 12))

        ttk.Button(form, text="Қосу", style="Accent.TButton", command=self._add_route).grid(row=0, column=6)

        columns = ("number", "stops", "interval", "trips")
        self.tree = ttk.Treeview(body, columns=columns, show="headings", height=8)
        self.tree.heading("number", text="№")
        self.tree.heading("stops", text="Аялдамалар")
        self.tree.heading("interval", text="Интервал")
        self.tree.heading("trips", text="Рейс / сағ")
        self.tree.column("number", width=70, anchor="center")
        self.tree.column("stops", width=310, anchor="w")
        self.tree.column("interval", width=100, anchor="center")
        self.tree.column("trips", width=100, anchor="center")
        self.tree.pack(fill="both", expand=True)

        footer = ttk.Frame(body, style="Card.TFrame")
        footer.pack(fill="x", pady=(10, 0))
        self.status_var = tk.StringVar(value="Дайын")
        ttk.Label(footer, textvariable=self.status_var).pack(side="left")
        ttk.Button(footer, text="Өшіру", command=self._delete_selected).pack(side="right")

    def _add_route(self) -> None:
        number = self.number_var.get().strip()
        stops = tuple(s.strip() for s in self.stops_var.get().split(",") if s.strip())
        try:
            interval = int(self.interval_var.get().strip())
        except ValueError:
            self.status_var.set("Қате: интервал бүтін сан болуы керек")
            return
        if not number or not stops:
            self.status_var.set("Қате: маршрут нөмірі мен аялдамаларды толтырыңыз")
            return
        self.routes.append(Route(number=number, stops=stops, interval=interval))
        self.number_var.set("")
        self.stops_var.set("")
        self.interval_var.set("15")
        self._refresh_table()
        self.status_var.set(f"{number} бағыты қосылды")

    def _delete_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        for idx in sorted((self.tree.index(item) for item in selected), reverse=True):
            del self.routes[idx]
        self._refresh_table()
        self.status_var.set("Таңдалған бағыт өшірілді")

    def _refresh_table(self) -> None:
        for row in self.tree.get_children():
            self.tree.delete(row)
        for route in self.routes:
            trips = route.trips_per_hour() if hasattr(route, "trips_per_hour") else 0
            self.tree.insert("", "end", values=(route.number, ", ".join(route.stops), f"{route.interval} мин", trips))

def main() -> None:
    app = CityBusApp()
    app.mainloop()

if __name__ == "__main__":
    main()