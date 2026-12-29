from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

from middlewares import (
    validar_id,
    validar_dados_figure,
    validar_altura_figure,
    validar_usuario,
    validar_login,
    verificar_arquivo
)

app = Flask(__name__)
CORS(app)

# Caminhos dos arquivos JSON
ARQUIVO_FIGURES = 'data/figures.json'
ARQUIVO_USUARIOS = 'data/usuarios.json'


# LOG GLOBAL
@app.before_request
def registrar_log():
    horario = datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    print(
        f'[Geek Figures] {horario} | '
        f'{request.method} | {request.path}'
    )


# FUNÇÕES DE LEITURA E GRAVAÇÃO
def carregar_figures():
    with open(ARQUIVO_FIGURES, 'r', encoding='utf-8') as arquivo:
        return json.load(arquivo)


def salvar_figures(figures):
    with open(ARQUIVO_FIGURES, 'w', encoding='utf-8') as arquivo:
        json.dump(figures, arquivo, ensure_ascii=False, indent=4)


def carregar_usuarios():
    with open(ARQUIVO_USUARIOS, 'r', encoding='utf-8') as arquivo:
        return json.load(arquivo)


def salvar_usuarios(usuarios):
    with open(ARQUIVO_USUARIOS, 'w', encoding='utf-8') as arquivo:
        json.dump(usuarios, arquivo, ensure_ascii=False, indent=4)


# VALIDAR CAMPOS COMPLETOS DO PRODUTO
def validar_campos_figure(dados):
    campos = ['personagem', 'franquia', 'tipo']

    if not all(dados.get(campo) for campo in campos):
        return False

    if dados['tipo'] not in ['Figure', 'Action Figure']:
        return False

    return True


# 1. LISTAR TODOS OS PRODUTOS
@app.route('/figures', methods=['GET'])
def listar_figures():

    if not verificar_arquivo(ARQUIVO_FIGURES):
        return jsonify({'erro': 'Arquivo não encontrado'}), 500

    figures = carregar_figures()

    return jsonify(figures), 200


# 2. BUSCAR PRODUTO POR ID
@app.route('/figures/<id>', methods=['GET'])
def buscar_figure(id):

    if not validar_id(id):
        return jsonify({'erro': 'ID inválido'}), 400

    figures = carregar_figures()

    for figure in figures:
        if figure['id'] == int(id):
            return jsonify(figure), 200

    return jsonify({'erro': 'Figure não encontrada'}), 404


# 3. CADASTRAR PRODUTO
@app.route('/figures', methods=['POST'])
def cadastrar_figure():

    dados = request.get_json(silent=True)

    if not validar_dados_figure(dados):
        return jsonify({'erro': 'Dados do produto inválidos'}), 400

    if not validar_altura_figure(dados):
        return jsonify({'erro': 'Altura inválida'}), 400

    if not validar_campos_figure(dados):
        return jsonify({'erro': 'Dados específicos inválidos'}), 400

    figures = carregar_figures()

    novo_id = max(
        [figure['id'] for figure in figures],
        default=0
    ) + 1

    novo_figure = dados.copy()
    novo_figure['id'] = novo_id

    figures.append(novo_figure)
    salvar_figures(figures)

    return jsonify(novo_figure), 201


# 4. EDITAR PRODUTO
@app.route('/figures/<id>', methods=['PUT'])
def editar_figure(id):

    if not validar_id(id):
        return jsonify({'erro': 'ID inválido'}), 400

    dados = request.get_json(silent=True)

    if not validar_dados_figure(dados):
        return jsonify({'erro': 'Dados do produto inválidos'}), 400

    if not validar_altura_figure(dados):
        return jsonify({'erro': 'Altura inválida'}), 400

    if not validar_campos_figure(dados):
        return jsonify({'erro': 'Dados específicos inválidos'}), 400

    figures = carregar_figures()

    for figure in figures:
        if figure['id'] == int(id):

            figure.update(dados)
            figure['id'] = int(id)

            salvar_figures(figures)

            return jsonify(figure), 200

    return jsonify({'erro': 'Figure não encontrada'}), 404


# 5. EXCLUIR PRODUTO
@app.route('/figures/<id>', methods=['DELETE'])
def excluir_figure(id):

    if not validar_id(id):
        return jsonify({'erro': 'ID inválido'}), 400

    figures = carregar_figures()

    for figure in figures:
        if figure['id'] == int(id):

            figures.remove(figure)
            salvar_figures(figures)

            return '', 204

    return jsonify({'erro': 'Figure não encontrada'}), 404


# 6. CADASTRAR USUÁRIO
@app.route('/usuarios', methods=['POST'])
def cadastrar_usuario():

    dados = request.get_json(silent=True)

    if not validar_usuario(dados):
        return jsonify({'erro': 'Dados do usuário inválidos'}), 400

    usuarios = carregar_usuarios()

    for usuario in usuarios:
        if usuario['email'].lower() == dados['email'].lower():
            return jsonify({'erro': 'E-mail já cadastrado'}), 409

    novo_usuario = {
        'nome': dados['nome'],
        'email': dados['email'],
        'senha': dados['senha']
    }

    usuarios.append(novo_usuario)
    salvar_usuarios(usuarios)

    return jsonify({
        'mensagem': 'Usuário cadastrado com sucesso',
        'nome': novo_usuario['nome'],
        'email': novo_usuario['email']
    }), 201


# 7. LOGIN
@app.route('/login', methods=['POST'])
def login():

    dados = request.get_json(silent=True)

    if not validar_login(dados):
        return jsonify({'erro': 'Informe e-mail e senha'}), 400

    usuarios = carregar_usuarios()

    for usuario in usuarios:
        if (
            usuario['email'].lower() == dados['email'].lower()
            and usuario['senha'] == dados['senha']
        ):
            return jsonify({
                'mensagem': 'Login realizado com sucesso',
                'nome': usuario['nome'],
                'email': usuario['email']
            }), 200

    return jsonify({'erro': 'E-mail ou senha incorretos'}), 401


# INICIAR SERVIDOR
if __name__ == '__main__':
    app.run(port=5000, debug=True)
