import math
import tkinter as tk
from tkinter import filedialog
from datetime import datetime

largura = 95
altura = 40
caracteres = ".,-~:;=!*#$@"

pontos = []
A = 0
B = 0


def carregar_obj(caminho):
    vertices = []
    with open(caminho, "r") as arquivo:
        for linha in arquivo:
            if linha.startswith("v "):
                partes = linha.split()
                x = float(partes[1])
                y = float(partes[2])
                z = float(partes[3])
                vertices.append((x, y, z))

    if not vertices:
        return []

    qtd = len(vertices)
    centro_x = sum(v[0] for v in vertices) / qtd
    centro_y = sum(v[1] for v in vertices) / qtd
    centro_z = sum(v[2] for v in vertices) / qtd

    centralizados = [
        (x - centro_x, y - centro_y, z - centro_z) for x, y, z in vertices
    ]

    maior = max(max(abs(x), abs(y), abs(z)) for x, y, z in centralizados)
    if maior == 0:
        maior = 1

    return [(x / maior, y / maior, z / maior) for x, y, z in centralizados]


def escolher_arquivo():
    global pontos
    caminho = filedialog.askopenfilename(
        title="Selecionar arquivo .obj",
        filetypes=[("Modelos 3D", "*.obj")]
    )
    if caminho:
        pontos = carregar_obj(caminho)
        if pontos:
            botao_abrir.place_forget()
            atualizar()


def atualizar():
    global A, B

    tela = [" "] * (largura * altura)
    zbuffer = [0] * (largura * altura)

    cos_A, sin_A = math.cos(A), math.sin(A)
    cos_B, sin_B = math.cos(B), math.sin(B)

    for x, y, z in pontos:
        x1 = x * cos_B - z * sin_B
        z1 = x * sin_B + z * cos_B

        y2 = y * cos_A - z1 * sin_A
        z2 = y * sin_A + z1 * cos_A

        distancia = 2.5 + z2
        if distancia <= 0:
            continue

        ooz = 1 / distancia
        xp = int(largura / 2 + 95 * ooz * x1)
        yp = int(altura / 2 - 47 * ooz * y2)

        if 0 <= xp < largura and 0 <= yp < altura:
            pos = xp + largura * yp
            if ooz > zbuffer[pos]:
                zbuffer[pos] = ooz
                brilho = (1 - z2) / 2
                indice = int(brilho * (len(caracteres) - 1))
                indice = max(0, min(indice, len(caracteres) - 1))
                tela[pos] = caracteres[indice]

    linhas = []
    for linha in range(altura):
        inicio = linha * largura
        linhas.append("".join(tela[inicio : inicio + largura]))

    label_ascii.config(text="\n".join(linhas))

    agora = datetime.now()
    label_hora.config(text=agora.strftime("%I:%M %p"))
    label_data.config(text=agora.strftime("%A, %B %d").upper())

    A += 0.02
    B += 0.04

    janela.after(30, atualizar)


janela = tk.Tk()
janela.title("ASCII Screensaver")
janela.geometry("800x600")
janela.configure(bg="black")
janela.resizable(False, False)

label_ascii = tk.Label(
    janela,
    text="",
    font=("Courier", 10),
    fg="white",
    bg="black",
    justify="left"
)
label_ascii.place(relx=0.5, rely=0.5, anchor="center")

label_hora = tk.Label(
    janela,
    text="",
    font=("Courier", 20, "bold"),
    fg="white",
    bg="black"
)
label_hora.place(relx=0.97, rely=0.03, anchor="ne")

label_data = tk.Label(
    janela,
    text="",
    font=("Courier", 9),
    fg="#888888",
    bg="black"
)
label_data.place(relx=0.97, rely=0.09, anchor="ne")

botao_abrir = tk.Button(
    janela,
    text="Selecionar arquivo .obj",
    font=("Courier", 12),
    fg="white",
    bg="#222222",
    activebackground="#444444",
    activeforeground="white",
    bd=0,
    padx=20,
    pady=10,
    command=escolher_arquivo
)
botao_abrir.place(relx=0.5, rely=0.5, anchor="center")

janela.mainloop()