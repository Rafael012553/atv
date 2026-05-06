from flask import Flask

app = Flask(__name__)

# 1. Saudação personalizada
@app.route('/ola/<nome>')
def ola(nome):
    return f'Olá, {nome}! Seja bem-vindo(a) ao sistema.'

# 2. Operação matemática
@app.route('/calculo/<int:n1>/<int:n2>')
def calculo(n1, n2):
    return f'A soma de {n1} + {n2} é {n1 + n2}'

# 3. Verificação de idade
@app.route('/idade/<nome>/<int:idade>')
def idade(nome, idade):
    if idade >= 18:
        return f'{nome} é maior de idade.'
    return f'{nome} é menor de idade.'

# 4. Produto com preço
@app.route('/produto/<nome>/<float:preco>')
def produto(nome, preco):
    return f'O produto {nome} custa R$ {preco:.2f}'

# 5. Mensagem repetida
@app.route('/repetir/<palavra>/<int:vezes>')
def repetir(palavra, vezes):
    return (palavra + ' ') * vezes


if __name__ == '__main__':
    app.run(debug=True)