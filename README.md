Geek Figures

Sobre o projeto

A Geek Figures é uma API desenvolvida para uma loja fictícia especializada na comercialização de figuras colecionáveis e action figures.

O sistema permite cadastrar, consultar, editar e excluir produtos, além de realizar o cadastro de usuários e autenticação por login.

Tecnologias utilizadas

- Python
- Flask
- Flask-CORS
- JSON
- Visual Studio Code

Integrantes

- [Fernanda Ferreira do Nascimento]
- [Miguel Arcanjo Barbosa Câmara]
- [Agnes de Apollos Nogueira]

Estrutura dos produtos

Cada produto possui os seguintes campos:

- ID
- Nome
- Preço
- Personagem
- Franquia
- Altura
- Tipo (Figure ou Action Figure)

Rotas da API

Método| Rota| Descrição
GET| /figures| Lista os produtos
GET| /figures/:id| Busca produto por ID
POST| /figures| Cadastra produto
PUT| /figures/:id| Edita produto
DELETE| /figures/:id| Exclui produto
POST| /usuarios| Cadastra usuário
POST| /login| Realiza login

Middlewares e validações

- validar_id: verifica se o ID é numérico.
- validar_dados_figure: valida nome e preço.
- validar_altura_figure: valida a altura da figura.
- validar_usuario: verifica os dados de cadastro.
- validar_login: verifica os dados de login.
- verificar_arquivo: verifica a existência do arquivo JSON.
- Log global: registra horário, método e rota acessada.

Como executar o projeto

1. Instale o Python.
2. Crie e ative um ambiente virtual.
3. Instale as dependências:

pip install -r requirements.txt

4. Execute o servidor:

python app.py

5. Acesse:

http://127.0.0.1:5000

Armazenamento

Os dados dos produtos e usuários são armazenados em arquivos JSON dentro da pasta "data".