from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import os
import json
import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'dev-secret')

# Simulando um banco de dados de pizzas (Estrutura de Dados/Back-End)
CARDAPIO = [
    {
        "id": 1,
        "nome": "Margherita",
        "ingredientes": "Molho de tomate, muçarela, manjericão fresco e azeite",
        "preco": 35.00
    },
    {
        "id": 2,
        "nome": "Calabresa",
        "ingredientes": "Molho de tomate, muçarela, calabresa fatiada e cebola",
        "preco": 38.00
    },
    {
        "id": 3,
        "nome": "Quatro Queijos",
        "ingredientes": "Molho de tomate, muçarela, gorgonzola, provolone e catupiry",
        "preco": 42.00
    },
    {
        "id": 4,
        "nome": "Frango com Catupiry",
        "ingredientes": "Molho de tomate, muçarela, frango desfiado e catupiry",
        "preco": 40.00
    },
    {
        "id": 5,
        "nome": "Portuguesa",
        "ingredientes": "Molho de tomate, muçarela, presunto, ovos, cebola e ervilha",
        "preco": 41.00
    },
    {
        "id": 6,
        "nome": "Chocolate com Morango",
        "ingredientes": "Chocolate ao leite derretido e morangos frescos fatiados",
        "preco": 45.00
    }
]

ORDERS_FILE = os.path.join(os.path.dirname(__file__), 'orders.json')
USERS_FILE = os.path.join(os.path.dirname(__file__), 'users.json')

def ensure_json_file(path):
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump([], f)

@app.route('/')
def home():
    # Renderiza o Front-End passando os dados do cardápio
    return render_template('index.html', pizzas=CARDAPIO)


@app.route('/api/pizzas', methods=['GET'])
def api_pizzas():
    return jsonify(CARDAPIO)


@app.route('/api/order', methods=['POST'])
def api_order():
    data = request.get_json(silent=True) or {}
    pizza_id = int(data.get('pizza_id', 0)) if data.get('pizza_id') else 0
    quantity = int(data.get('quantity', 1)) if data.get('quantity') else 1
    customer_name = (data.get('name') or '').strip()
    address = (data.get('address') or '').strip()

    if not customer_name or not address or pizza_id == 0:
        return jsonify({'error': 'Por favor, preencha nome, endereço e selecione uma pizza.'}), 400

    pizza = next((p for p in CARDAPIO if p['id'] == pizza_id), None)
    if not pizza:
        return jsonify({'error': 'Pizza selecionada não encontrada.'}), 404

    order = {
        'id': int(datetime.datetime.utcnow().timestamp() * 1000),
        'pizza_id': pizza_id,
        'pizza_nome': pizza['nome'],
        'quantity': quantity,
        'customer_name': customer_name,
        'address': address,
        'total': round(pizza['preco'] * quantity, 2),
        'created_at': datetime.datetime.utcnow().isoformat() + 'Z'
    }

    ensure_json_file(ORDERS_FILE)
    with open(ORDERS_FILE, 'r+', encoding='utf-8') as f:
        try:
            orders = json.load(f)
        except Exception:
            orders = []
        orders.append(order)
        f.seek(0)
        json.dump(orders, f, ensure_ascii=False, indent=2)
        f.truncate()

    return jsonify({'message': f'Pedido recebido: {order["pizza_nome"]} x{order["quantity"]} — Total R$ {order["total"]:.2f}', 'order': order})


@app.route('/api/register', methods=['POST'])
def api_register():
    data = request.get_json(silent=True) or {}
    full_name = (data.get('full_name') or '').strip()
    email = (data.get('email') or '').strip()
    cpf = (data.get('cpf') or '').strip()
    address = (data.get('address') or '').strip()

    if not full_name or not email or not cpf or not address:
        return jsonify({'error': 'Por favor preencha todos os campos de cadastro.'}), 400

    if '@' not in email or '.' not in email:
        return jsonify({'error': 'Informe um e-mail válido.'}), 400

    cpf_digits = ''.join(ch for ch in cpf if ch.isdigit())
    if len(cpf_digits) != 11:
        return jsonify({'error': 'CPF deve conter 11 dígitos numéricos.'}), 400

    ensure_json_file(USERS_FILE)
    with open(USERS_FILE, 'r+', encoding='utf-8') as f:
        try:
            users = json.load(f)
        except Exception:
            users = []

        existing = next((u for u in users if u.get('email') == email or u.get('cpf') == cpf_digits), None)
        if existing:
            return jsonify({'error': 'Já existe um cadastro com este e-mail ou CPF.'}), 409

        user = {
            'id': int(datetime.datetime.utcnow().timestamp() * 1000),
            'full_name': full_name,
            'email': email,
            'cpf': cpf_digits,
            'address': address,
            'created_at': datetime.datetime.utcnow().isoformat() + 'Z'
        }
        users.append(user)
        f.seek(0)
        json.dump(users, f, ensure_ascii=False, indent=2)
        f.truncate()

    return jsonify({'message': 'Cadastro realizado com sucesso! Bem-vindo à Pizzaria Pythonica.', 'user': user})


@app.route('/order', methods=['POST'])
def order():
    form = request.form
    try:
        pizza_id = int(form.get('pizza_id', 0))
        quantity = int(form.get('quantity', 1))
        customer_name = (form.get('name') or '').strip()
        address = (form.get('address') or '').strip()

        if not customer_name or not address or pizza_id == 0:
            flash('Por favor, preencha nome, endereço e selecione uma pizza.', 'danger')
            return redirect(url_for('home'))

        pizza = next((p for p in CARDAPIO if p['id'] == pizza_id), None)
        if not pizza:
            flash('Pizza selecionada não encontrada.', 'danger')
            return redirect(url_for('home'))

        order = {
            'id': int(datetime.datetime.utcnow().timestamp() * 1000),
            'pizza_id': pizza_id,
            'pizza_nome': pizza['nome'],
            'quantity': quantity,
            'customer_name': customer_name,
            'address': address,
            'total': round(pizza['preco'] * quantity, 2),
            'created_at': datetime.datetime.utcnow().isoformat() + 'Z'
        }

        # garante arquivo
        ensure_json_file(ORDERS_FILE)

        # salva pedido
        with open(ORDERS_FILE, 'r+', encoding='utf-8') as f:
            try:
                orders = json.load(f)
            except Exception:
                orders = []
            orders.append(order)
            f.seek(0)
            json.dump(orders, f, ensure_ascii=False, indent=2)
            f.truncate()

        flash(f'Pedido recebido: {order["pizza_nome"]} x{order["quantity"]} — Total R$ {order["total"]:.2f}', 'success')
        return redirect(url_for('home'))
    except Exception:
        flash('Erro ao processar pedido. Tente novamente.', 'danger')
        return redirect(url_for('home'))

@app.route('/register', methods=['POST'])
def register():
    form = request.form
    try:
        full_name = (form.get('full_name') or '').strip()
        email = (form.get('email') or '').strip()
        cpf = (form.get('cpf') or '').strip()
        address = (form.get('address') or '').strip()

        if not full_name or not email or not cpf or not address:
            flash('Por favor preencha todos os campos de cadastro.', 'danger')
            return redirect(url_for('home'))

        if '@' not in email or '.' not in email:
            flash('Informe um e-mail válido.', 'danger')
            return redirect(url_for('home'))

        cpf_digits = ''.join(ch for ch in cpf if ch.isdigit())
        if len(cpf_digits) != 11:
            flash('CPF deve conter 11 dígitos numéricos.', 'danger')
            return redirect(url_for('home'))

        ensure_json_file(USERS_FILE)
        with open(USERS_FILE, 'r+', encoding='utf-8') as f:
            try:
                users = json.load(f)
            except Exception:
                users = []

            existing = next((u for u in users if u.get('email') == email or u.get('cpf') == cpf_digits), None)
            if existing:
                flash('Já existe um cadastro com este e-mail ou CPF.', 'warning')
                return redirect(url_for('home'))

            user = {
                'id': int(datetime.datetime.utcnow().timestamp() * 1000),
                'full_name': full_name,
                'email': email,
                'cpf': cpf_digits,
                'address': address,
                'created_at': datetime.datetime.utcnow().isoformat() + 'Z'
            }
            users.append(user)
            f.seek(0)
            json.dump(users, f, ensure_ascii=False, indent=2)
            f.truncate()

        flash('Cadastro realizado com sucesso! Bem-vindo à Pizzaria Pythonica.', 'success')
        return redirect(url_for('home'))
    except Exception:
        flash('Erro ao processar cadastro. Tente novamente.', 'danger')
        return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)