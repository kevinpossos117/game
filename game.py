import tkinter as tk
import random
import threading
import time

# ------------------------------
# Configuración de niveles
# ------------------------------
NIVELES = [
    {"bolas": 20, "tiempo_pantalla": 3, "aparicion": 3, "intervalo": 0.4, "multiplicador_rojo": 2},
    {"bolas": 30, "tiempo_pantalla": 2.8, "aparicion": 3, "intervalo": 0.35, "multiplicador_rojo": 3},
    {"bolas": 40, "tiempo_pantalla": 2, "aparicion": 4, "intervalo": 0.3, "multiplicador_rojo": 3},
    {"bolas": 50, "tiempo_pantalla": 1.5, "aparicion": 5, "intervalo": 0.25, "multiplicador_rojo": 5},
    {"bolas": 60, "tiempo_pantalla": 1, "aparicion": 6, "intervalo": 0.2, "multiplicador_rojo": 5},
]

CANVAS_WIDTH = 700
CANVAS_HEIGHT = 500
BOLA_RADIO = 20
MAX_BOLAS_SIMULTANEAS = 10

# ------------------------------
# Clase del Juego
# ------------------------------
class JuegoPunteria:
    def __init__(self, root):
        self.root = root
        self.root.title("🎈 Explota las Bolas 🎈")
        self.root.configure(bg="#f0f0f0")
        self.nivel_actual = 0
        self.bolas = []
        self.running = False

        # ------------------------------
        # MENÚ INICIAL
        # ------------------------------
        self.menu_frame = tk.Frame(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="#4d79ff")
        self.menu_frame.pack_propagate(0)
        self.menu_frame.pack()

        self.label_titulo = tk.Label(self.menu_frame, text="🎈 Explota las Bolas 🎈", font=("Comic Sans MS", 36, "bold"), fg="white", bg="#4d79ff")
        self.label_titulo.pack(pady=50)

        self.btn_jugar = tk.Button(self.menu_frame, text="Jugar", font=("Comic Sans MS", 20), bg="#33cc33", fg="white", width=15, command=self.iniciar_juego)
        self.btn_jugar.pack(pady=20)

        self.btn_salir = tk.Button(self.menu_frame, text="Salir", font=("Comic Sans MS", 20), bg="#ff4d4d", fg="white", width=15, command=root.quit)
        self.btn_salir.pack(pady=20)

        # ------------------------------
        # FRAME DEL JUEGO
        # ------------------------------
        self.frame_top = tk.Frame(root, bg="#f0f0f0")
        self.frame_bottom = tk.Frame(root, bg="#f0f0f0")
        self.canvas = tk.Canvas(root, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="#e6f7ff", highlightthickness=3, highlightbackground="#3399ff")

        self.label_tiempo = tk.Label(self.frame_top, text="Tiempo: 0.0 s", font=("Comic Sans MS", 16), fg="#333")
        self.label_nivel = tk.Label(self.frame_top, text=f"Nivel: 1", font=("Comic Sans MS", 16), fg="#333")
        self.label_restantes = tk.Label(self.frame_top, text=f"Bolas restantes: 0", font=("Comic Sans MS", 16), fg="#333")

        self.btn_iniciar = tk.Button(self.frame_bottom, text="Iniciar Nivel", font=("Comic Sans MS", 14), bg="#33cc33", fg="white", command=self.iniciar_nivel, width=12)
        self.btn_siguiente = tk.Button(self.frame_bottom, text="Siguiente Nivel", font=("Comic Sans MS", 14), bg="#3399ff", fg="white", command=self.siguiente_nivel, width=12, state="disabled")

    # ------------------------------
    # Iniciar juego desde menú
    # ------------------------------
    def iniciar_juego(self):
        self.menu_frame.pack_forget() # Ocultar menú

        # Mostrar interfaz del juego
        self.frame_top.pack(pady=10)
        self.frame_bottom.pack(pady=5)
        self.canvas.pack(padx=10, pady=10)

        self.label_tiempo.pack(side="left", padx=10)
        self.label_nivel.pack(side="left", padx=10)
        self.label_restantes.pack(side="left", padx=10)
        self.btn_iniciar.pack(side="left", padx=10)
        self.btn_siguiente.pack(side="right", padx=10)

    # ------------------------------
    # Iniciar nivel
    # ------------------------------
    def iniciar_nivel(self):
        self.running = True
        self.canvas.delete("all")
        self.bolas.clear()
        self.tiempo = 0
        self.label_tiempo.config(text="Tiempo: 0.0 s")
        self.bolas_explotadas = 0

        self.nivel_info = NIVELES[self.nivel_actual]
        self.bolas_restantes = self.nivel_info["bolas"]
        self.bolas_por_crear = self.nivel_info["bolas"]

        self.label_nivel.config(text=f"Nivel: {self.nivel_actual + 1}")
        self.label_restantes.config(text=f"Bolas restantes: {self.bolas_restantes}")

        self.btn_iniciar.config(state="disabled")
        self.btn_siguiente.config(state="disabled")

        threading.Thread(target=self.temporizador, daemon=True).start()
        threading.Thread(target=self.control_bolas, daemon=True).start()

    # ------------------------------
    # Temporizador
    # ------------------------------
    def temporizador(self):
        while self.running and self.bolas_restantes > 0:
            time.sleep(0.1)
            self.tiempo += 0.1
            self.label_tiempo.config(text=f"Tiempo: {self.tiempo:.1f} s")
        if self.bolas_restantes == 0:
            self.running = False
            self.btn_siguiente.config(state="normal")

    # ------------------------------
    # Control de aparición de bolas
    # ------------------------------
    def control_bolas(self):
        while self.running and self.bolas_restantes > 0:
            if len(self.bolas) < MAX_BOLAS_SIMULTANEAS and self.bolas_por_crear > 0:
                to_create = min(self.nivel_info["aparicion"], MAX_BOLAS_SIMULTANEAS - len(self.bolas), self.bolas_por_crear)
                for _ in range(to_create):
                    self.crear_bola(self.nivel_info["tiempo_pantalla"])
                    self.bolas_por_crear -= 1
            time.sleep(self.nivel_info["intervalo"])

    # ------------------------------
    # Crear bola
    # ------------------------------
    def crear_bola(self, tiempo_pantalla, tipo=None):
        x = random.randint(BOLA_RADIO, CANVAS_WIDTH - BOLA_RADIO)
        y = random.randint(BOLA_RADIO, CANVAS_HEIGHT - BOLA_RADIO)
        if tipo is None:
            c = random.random()
            if c < 0.15: # 15% roja
                tipo = "roja"
                color = "#FF0000"
            else:
                tipo = random.choice(["verde_claro", "verde_oscuro"])
                color = "#00FF7F" if tipo=="verde_claro" else "#006400"
        else:
            color = {"roja": "#FF0000", "verde_claro": "#00FF7F", "verde_oscuro": "#006400"}[tipo]

        bola = self.canvas.create_oval(x-BOLA_RADIO, y-BOLA_RADIO, x+BOLA_RADIO, y+BOLA_RADIO, fill=color, outline="")
        self.bolas.append((bola, tipo))
        self.canvas.tag_bind(bola, "<Button-1>", lambda e, b=bola, t=tipo: self.explotar_bola(b, t))
        self.root.after(int(tiempo_pantalla*1000), lambda b=bola: self.desaparecer_bola(b))

    # ------------------------------
    # Explotar bola
    # ------------------------------
    def explotar_bola(self, bola, tipo):
        if (bola, tipo) in self.bolas:
            self.canvas.delete(bola)
            self.bolas.remove((bola, tipo))
            self.bolas_explotadas += 1
            self.bolas_restantes -= 1
            if self.bolas_restantes < 0:
                self.bolas_restantes = 0

            # Roja trampa suma bolas al contador
            if tipo == "roja":
                mult = self.nivel_info["multiplicador_rojo"]
                self.bolas_restantes += mult
                self.bolas_por_crear += mult

            self.label_restantes.config(text=f"Bolas restantes: {self.bolas_restantes}")

    # ------------------------------
    # Desaparecer bola
    # ------------------------------
    def desaparecer_bola(self, bola):
        for b, t in self.bolas:
            if b == bola:
                self.canvas.delete(b)
                self.bolas.remove((b, t))
                if self.bolas_por_crear > 0 or self.bolas_restantes > 0:
                    self.root.after(500, lambda: self.crear_bola(self.nivel_info["tiempo_pantalla"]))
                break

    # ------------------------------
    # Siguiente nivel
    # ------------------------------
    def siguiente_nivel(self):
        if self.nivel_actual < len(NIVELES) - 1:
            self.nivel_actual += 1
            self.iniciar_nivel()
        else:
            self.canvas.delete("all")
            self.canvas.create_text(CANVAS_WIDTH//2, CANVAS_HEIGHT//2,
                                    text="🎉 ¡Felicidades! 🎉\nHas completado todos los niveles",
                                    font=("Comic Sans MS", 24), fill="green")
            self.btn_iniciar.config(state="normal")
            self.btn_siguiente.config(state="disabled")

# ------------------------------
# Ejecutar juego
# ------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    juego = JuegoPunteria(root)
    root.mainloop()
