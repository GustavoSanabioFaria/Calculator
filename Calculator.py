import tkinter as tk

# Variável global para armazenar a expressão
expressao = ""

# --- Funções da Calculadora ---

def atualizar_display(valor):
    """Adiciona o valor (número ou operador) ao display."""
    global expressao
    # Limpa a expressão se o resultado da operação anterior for exibido
    if expressao == "Erro" or expressao.startswith("Resultado:"):
        expressao = ""
    
    expressao += str(valor)
    # Atualiza o texto no campo de entrada
    display.delete(0, tk.END)
    display.insert(0, expressao)

def limpar_display():
    """Limpa a expressão e o display."""
    global expressao
    expressao = ""
    display.delete(0, tk.END)

def calcular():
    """Calcula a expressão matemática no display."""
    global expressao
    try:
        # Usa a função eval() para avaliar a expressão como código Python
        resultado = str(eval(expressao))
        expressao = resultado  # Armazena o resultado para continuar a operação
        
        display.delete(0, tk.END)
        display.insert(0, resultado)
        
    except (SyntaxError, ZeroDivisionError, NameError, TypeError):
        # Trata erros como divisão por zero ou sintaxe incorreta
        display.delete(0, tk.END)
        display.insert(0, "Erro")
        expressao = "Erro"

# --- Configuração da Janela Principal (Root) ---

janela = tk.Tk()
janela.title("Calculadora Simples")
janela.resizable(False, False) # Impede o redimensionamento da janela

# --- Campo de Exibição (Display) ---

# Cria um widget Entry (campo de texto) para exibir a expressão e o resultado
display = tk.Entry(
    janela,
    width=20,
    font=('Arial', 18),
    bd=5, # Borda
    relief=tk.FLAT, # Estilo da borda
    justify='right' # Alinha o texto à direita
)
# Posiciona o display na primeira linha (row 0), ocupando todas as colunas (columnspan 4)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# --- Definição dos Botões ---

# Define a lista de botões a serem criados no layout de grade
botoes = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

# Inicializa as variáveis de controle da grade (grid)
linha = 1
coluna = 0

# --- Criação e Posicionamento dos Botões ---

for texto_botao in botoes:
    # Cria o widget Button
    botao = tk.Button(
        janela,
        text=texto_botao,
        font=('Arial', 14),
        padx=10,
        pady=10,
        width=4,
        height=2
    )
    
    # Configura o comando (ação) do botão
    if texto_botao == 'C':
        botao.config(command=limpar_display, bg='#ff6347') # Cor de fundo para o 'C'
    elif texto_botao == '=':
        botao.config(command=calcular, bg='#4682b4') # Cor de fundo para o '='
    else:
        # Passa o texto do botão como argumento para a função atualizar_display
        botao.config(command=lambda t=texto_botao: atualizar_display(t))
    
    # Posiciona o botão na grade
    botao.grid(row=linha, column=coluna, padx=5, pady=5)
    
    # Atualiza a posição da grade para o próximo botão
    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1

# --- Loop Principal ---

# Inicia o loop principal que mantém a janela aberta e responsiva
janela.mainloop()