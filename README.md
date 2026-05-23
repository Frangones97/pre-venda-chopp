# Sistema Web de Pré-Venda de Chopp por Lotes

Sistema web acadêmico desenvolvido para gerenciar campanhas de pré-venda de chopp de vinho por meio de lotes com preços progressivos.

O sistema permite cadastrar campanhas, gerenciar lotes, registrar pedidos, acompanhar vendas e atualizar automaticamente o lote ativo quando a meta de venda é atingida.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- Git
- Github

## Funcionalidades

- Página inicial dinâmica com informações da campanha ativa;
- Página de detalhes da campanha;
- Página de compra com registro de pedidos;
- Cadastro e listagem de campanhas;
- Cadastro e listagem de lotes;
- Validação para permitir apenas um lote ativo por campanha;
- Troca automática de lote quando a meta é atingida;
- Dashboard administrativo com dados reais do banco de dados;
- Exibição de pedidos recentes;
- Cálculo de faturamento parcial;
- Painel administrativo do Djano.

---

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Frangones97/pre-venda-chopp.git
cd pre-venda-chopp
```

### 2. Criar e ativar o ambiente virtual no Windows

```bash
python -m venv venv
.\venv\Scripts\Activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar as migrações

```bash
python manage.py migrate
```

### 5. Rodar o servidor local

```bash
python manage.py runserver
```

Depois acesse no navegador:

```text
http://127.0.0.1:8000/
```

---

## Bancdo de dados de demonstração

O projeto inclui um banco SQLite (`db.sqlite3`) com dados fictícios para facilitar a avaliação local do sistema.

O banco já contém campanhas, lotes e pedidos de exemplo.

Caso deseje recriar o banco do zero, remova o arquivo `db.sqlite3` e execute:

```bash
python manage.py migrate
```

Depois crie um novo usuário administrador:

```bash
python manage.py createsuperuser
```

---

## Acesso administrativo

Painel administrativo:

```text
Usuário: admin
Senha: admin@123
```

Este usuário foi criado apenas para fins acadêmicos e testes locais do sistema.

---

## Rotas Principais

```text
/               Página inicial
/campanha/      Detalhes da campanha
/comprar/       Página de compra
/dashboard/     Dashboard administrativo
/campanhas/     Gerenciamento de campanhas
/lotes/         Gerenciamento de lotes
/admin/         Painel administrativo do Django
```

---

## Observação

Este projeto foi desenvolvido para fins acadêmicos e executa localmente por meio do servidor de desenvolvimento do Django.

A hospedagem em nuvem e integrações com APIs externas não fazem parte do escopo desta etapa do projeto