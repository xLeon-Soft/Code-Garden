import tkinter as tk

nombre_cancion = "Ew - Joji"

letras = [
    "Who Knows?",
    "I said who knows?",
    "ooh, teach me to love just to let me go",
    "I can´t believe that i´m not enough",
    "Not enough",
    "And so long, no one will be here to save you",
    "And no one will be here to let you know",
    "Let you know..."
]

indice = 0

def cambiar_letra(event=None):
    global indice
    indice += 1
    if indice >= len(letras):
        indice = 0
    texto.config(text=letras[indice])

root = tk.Tk()
root.title("Music Message")
root.geometry("350x210")
root.resizable(False, False)
root.configure(bg="#E9F0E8")

root.bind("<Return>", cambiar_letra)

card = tk.Frame(
    root,
    bg="#F8F8F8",
    highlightthickness=2,
    highlightbackground="#6A6A6A"
)
card.pack(fill="both", expand=True, padx=12, pady=12)

top_bar = tk.Frame(card, bg="#B34D4D", height=36)
top_bar.pack(fill="x")
top_bar.pack_propagate(False)

dots = tk.Frame(top_bar, bg="#B34D4D")
dots.pack(side="left", padx=8)

for color in ["#E09393", "#D97777", "#CF6565"]:
    c = tk.Canvas(dots, width=12, height=12, bg="#B34D4D", highlightthickness=0)
    c.pack(side="left", padx=2, pady=10)
    c.create_oval(2, 2, 10, 10, fill=color, outline=color)

titulo = tk.Label(
    top_bar,
    text=nombre_cancion,
    bg="#B34D4D",
    fg="white",
    font=("Trebuchet MS", 8, "bold")
)
titulo.pack(side="left", padx=8)

contenido = tk.Frame(card, bg="#F8F8F8")
contenido.pack(fill="both", expand=True, padx=12, pady=8)

fila_superior = tk.Frame(contenido, bg="#F8F8F8")
fila_superior.pack(fill="x", pady=(4, 8))

icono = tk.Canvas(
    fila_superior,
    width=42,
    height=42,
    bg="#F8F8F8",
    highlightthickness=0
)
icono.pack(side="left", padx=(4, 10))
icono.create_oval(3, 3, 39, 39, fill="#B34D4D", outline="#B34D4D")
icono.create_text(21, 21, text="♪", fill="white", font=("Georgia", 14, "bold"))

texto = tk.Label(
    fila_superior,
    text=letras[indice],
    bg="#F8F8F8",
    fg="#7F3737",
    font=("Georgia", 11, "bold"),
    wraplength=220,
    justify="center"
)
texto.pack(side="left", fill="both", expand=True)

boton_frame = tk.Frame(contenido, bg="#F8F8F8")
boton_frame.pack(fill="both", expand=True)

boton = tk.Button(
    boton_frame,
    text="OK",
    command=cambiar_letra,
    bg="#B34D4D",
    fg="white",
    font=("Trebuchet MS", 9, "bold"),
    relief="flat",
    width=6,
    height=1,
    cursor="hand2",
    activebackground="#9A4242",
    activeforeground="white",
    bd=0
)
boton.place(relx=0.5, rely=0.5, anchor="center")

boton.focus_set()

root.mainloop()