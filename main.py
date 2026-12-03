# UMBRELLA CORPORATION
import tkinter as tk
from PIL import Image, ImageTk

print("Pillow funcionando!")

# CONFIGURAÇÕES DA JANELA

window = tk.Tk()
window.title("Umbrella Corps - Access")
window.geometry("3000x1000")
window.configure(bg = "#000000")

# PRINCIPAL

principal = tk.Frame(
    window, bg = "#000000"
)
principal.place(
    x=0,
    y=0,
    relwidth=1,
    relheight=1
)

# LOGO E TÍTULO

frame_top = tk.Frame(
    principal, bg = "#000000",
)
frame_top.pack(pady = (10, 20))

image = Image.open(r"C:\Users\Alfre\Downloads\Umbrella Corporation\Logo.png")
image = image.resize((400, 300))
logo = ImageTk.PhotoImage(image)

simbolo = tk.Label(
    frame_top, image = logo,
    bg = "#000000"
)
simbolo.pack(pady = (0, 10))

title = tk.Label(
  frame_top, text = "UMBRELLA CORPORATION",
  font = ("Arial", 26, "bold"),
  fg = "#FFFFFF",
  bg = "#6B0606"
)
title.pack()

subtitle = tk.Label(
    frame_top, text = "CENTRO DE PESQUISA BIOLÓGICO",
    font = ("Arial", 10, "italic"),
    fg = "#FFFFFF",
    bg = "#121111"
)
subtitle.pack(pady = (5))

# LOGIN USER

frame_login = tk.Frame(
    principal, bg = "#121111",
    padx = 45,
    pady = 45
)
frame_login.pack()

id = tk.Label(
    frame_login, text = "ACESSO RESTRITO",
    font = ("Arial", 16, "bold"),
    fg = "#FFFFFF",
    bg = "#121111"
)
id.pack(pady = (0, 20))

# USUÁRIO

user = tk.Label(
  frame_login, text = "Usuário:",
  font = ("Arial", 14, "bold"),
  fg = "#FFFFFF",
  bg = "#6E0404"
)
user.pack(anchor = "w", pady = (0, 5))

campo_user = tk.Entry(
  frame_login, font = ("Arial", 12),
  width = 30,
  bg = "#FFFFFF",
  fg = "#151515",
  relief = "flat"
)
campo_user.pack(pady = (0, 20), ipady = 5)

# SENHA

password = tk.Label(
    frame_login, text = "Senha:",
    font = ("Arial", 14, "bold"),
    fg = "#FFFFFF",
    bg = "#6B0606"
)
password.pack(anchor = "w",pady = (0, 5))

campo_password = tk.Entry(
    frame_login, font = ("Arial", 12),
    width = 30,
    show = "*",
    bg = "#FFFFFF",
    fg = "#151515",
    relief = "flat"
)
campo_password.pack(pady = (0, 20), ipady = 5)

# BOTÃO DE ACESSO

def mostrar_historia():
    principal.place_forget()

    frame_historia.place(
        x=0,
        y=0,
        relwidth=1,
        relheight=1
    )

button = tk.Button(
    frame_login, text = "Entrar",
    font = ("Arial", 12, "bold"),
    fg = "#FFFFFF",
    bg = "#000000",
    activebackground = "#6B0606",
    activeforeground = "#FFFFFF",
    width = 27,
    relief = "flat",
    cursor = "hand2",
    command=mostrar_historia,
)
button.pack(ipady = 7)

# AVISO DE SEGURANÇA

warning = tk.Label(
  principal, text = "ACESSO SEM AUTORIZAÇÃO É ESTRITAMENTE PROIBIDO.",
  font = ("Arial", 8, "italic"),
  fg = "#FFFFFF",
  bg = "#343232"
)
warning.pack(pady = 20)






# =================================
# SEGUNDA TELA - HISTORIA
# =================================

frame_historia = tk.Frame(
    window,
    bg="#121111"
)

# Carregar imagem de fundo
fundo = Image.open(r"C:\Users\Alfre\Downloads\Umbrella Corporation\Empresa.jpg")
fundo = fundo.resize((3000, 1000))
imagem_fundo = ImageTk.PhotoImage(fundo)

# Colocar imagem na tela
background = tk.Label(
    frame_historia,
    image=imagem_fundo
)

background.place(
    x=0,
    y=0,
    relwidth=1,
    relheight=1
)

# Painel dos dialogos
quadro_dialogo = tk.Frame(
    frame_historia,
    bg="#121111",
    padx=40,
    pady=40
)

quadro_dialogo.place(
    relx=0.5,
    rely=0.75,
    anchor="center",
    width=650
)

# Titulo do dialogo
titulo_dialogo = tk.Label(
    quadro_dialogo,
    text="MENSAGEM DA UMBRELLA CORPORATION",
    font=("Arial", 14, "bold"),
    fg="#C62828",
    bg="#121111"
)

titulo_dialogo.pack(pady=5)

# Texto da historia
texto_historia = tk.Label(
    quadro_dialogo,
    text="ACESSO AO BANCO DE DADOS AUTORIZADO.",
    font=("Arial", 12),
    fg="white",
    bg="#1B1818",
    wraplength=580,
    justify="center"
)

texto_historia.pack(pady=15)

# Botao proximo
botao_proximo = tk.Button(
    quadro_dialogo,
    text="PRÓXIMO",
    font=("Arial", 10, "bold"),
    bg="#8B0000",
    fg="white",
    width=15
)

botao_proximo.pack(pady=5)


# Lista de mensagens
historia = [
    "Bem-vindo à Umbrella Corporation. Você acaba de ser designado para nosso departamento de pesquisas biológicas.",

    "Nossa organização desenvolve pesquisas avançadas na área de biotecnologia e manipulação genética.",

    "Entretanto, alguns experimentos resultaram no surgimento de organismos com características desconhecidas.",

    "Sua missão será registrar, classificar e documentar todas as criaturas identificadas pela organização.",

    "Mantenha os registros atualizados. Todas as informações devem permanecer no banco de dados da empresa.",

    "Acesse o banco de dados e inicie sua catalogação."

    "Cuidado para não deixar nenhuma informação escapar. A segurança da Umbrella Corporation depende de você."
]

# Indica qual mensagem está aparecendo
pagina_atual = 0


def proximo_balao():
    global pagina_atual

    pagina_atual += 1

    if pagina_atual < len(historia):
        texto_historia.config(
            text=historia[pagina_atual]
        )

    else:
        texto_historia.config(
            text="Comece a catalogar."
        )

        botao_proximo.config(
            text="CONTINUAR"
        )


# Ligar o botao à função
botao_proximo.config(
    command=proximo_balao
)

def mostrar_historia():
    principal.place_forget()
    frame_historia.place(
        x=0,
        y=0,
        relwidth=1,
        relheight=1
    )

window.mainloop()