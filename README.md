# 🍕 Pizzaria Pythonica - Menu Web App

Este é um projeto de aplicação web simples para uma pizzaria, desenvolvido com o objetivo de demonstrar habilidades práticas de desenvolvimento Full Stack utilizando **Python** no Back-End e **HTML/Bootstrap** no Front-End.

O sistema renderiza dinamicamente um cardápio com 6 tipos de pizzas, estruturadas em uma coleção de dados que simula a lógica de consultas e persistência de um banco de dados.

---

## 🚀 Tecnologias Utilizadas

- **Back-End:** Python 3 e Flask (Micro-framework)
- **Front-End:** HTML5, CSS3 e Bootstrap 5 (Design responsivo e moderno)
- **Lógica de Dados:** Estrutura de dicionários em Python para simulação de entidades de banco de dados.

---

## 🎯 Conceitos Praticados neste Projeto

Como estudante de **Sistemas para Internet** com foco em desenvolvimento de software, este projeto foi idealizado para aplicar e consolidar os seguintes conceitos:
- **Rotas e Servidores:** Criação e gerenciamento de rotas web utilizando Flask.
- **Renderização Dinâmica:** Passagem de dados do servidor (Back-End) para a interface de usuário (Front-End) utilizando a engine de templates Jinja2.
- **Responsividade:** Construção de uma interface fluida que se adapta a telas de celulares, tablets e computadores usando Bootstrap.
- **Boas Práticas:** Organização limpa de arquivos seguindo o padrão de arquitetura sugerido para micro-frameworks.

---

## 🛠️ Como Executar o Projeto Localmente

Certifique-se de ter o Python instalado em sua máquina.

### 1. Clonar o Repositório
```bash
git clone [https://github.com/SEU_USUARIO/pizzaria-flask.git](https://github.com/SEU_USUARIO/pizzaria-flask.git)
cd pizzaria-flask
```

### 2. Criar e ativar o ambiente virtual
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1  # PowerShell
# ou
.venv\Scripts\activate.bat  # Prompt de comando
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Executar o servidor Flask
```bash
python app.py
```

### 5. Acessar o projeto
- Local: `http://localhost:5000`
- Rede local: `http://192.168.1.2:5000`

> Se desejar acessar de outro dispositivo na mesma rede, o servidor já está configurado para escutar em `0.0.0.0`.

---

## 📡 Endpoints da API JSON
A aplicação agora disponibiliza rotas REST em JSON para consumo por front-ends ou clientes HTTP.

### `GET /api/pizzas`
Retorna o cardápio completo em JSON.

### `POST /api/register`
Registra um usuário.

Exemplo:
```bash
curl -X POST http://localhost:5000/api/register \
  -H "Content-Type: application/json" \
  -d '{"full_name":"Teste","email":"teste@ex.com","cpf":"12345678901","address":"Rua A"}'
```

### `POST /api/order`
Cria um pedido.

Exemplo:
```bash
curl -X POST http://localhost:5000/api/order \
  -H "Content-Type: application/json" \
  -d '{"pizza_id":1,"quantity":1,"name":"Cliente","address":"Rua B"}'
```

Esses endpoints retornam respostas JSON com `message` e detalhes do cadastro/pedido em caso de sucesso.
