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
- Painel administrativo do Django.

---

## Pré-requisitos

Antes de executar o projeto, é necessário ter instalado no computador:

- Python;
- Git;
- VSCode ou outro editor de código.

Para verificar se o Python está instalado, execute no terminal:

```bash
python --version
```

Para verificar se o Git está instalado, execute:

```bash
git --version
```

Caso algum desses comandos não seja reconhecido, será necessário instalar a ferramenta correspondente antes de continuar.

---

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Frangones97/pre-venda-chopp.git
```

Depois, entre na pasta do projeto:
```bash
cd pre-venda-chopp
```

### 2. Criar e ativar o ambiente virtual no Windows

```bash
python -m venv venv
```

Depois, ative o ambiente virtual:

```bash
.\venv\Scripts\Activate
```

Quando a venv estiver ativa, o terminal deverá exibir algo parecido com:

```text
(venv) PS C:\...\pre-venda-chopp>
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

## Banco de dados de demonstração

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

## Problemas comuns no Windows

### Python não reconhecido

Se aparecer uma mensagem informando que o Python não foi encontrado, instale o Python pelo site oficial:

```text
https://www.python.org/downloads/
```

Durante a instalação, marque a opção:

```text
Add python.exe to PATH
```

Após a instalação, feche e abra novamente o terminal.

Também é possível usar o comando `py` no lugar de `python`, caso esteja disponível:

```bash
py -m venv venv
```

---

### Git não reconhecido

Se o comando `git` não for reconhecido, instale o Git para Windows:

```text
https://git-scm.com/download/win
```

Durante a instalação, mantenha habilitada a opção que permite usar o Git pelo terminal.

Depois de instalar, feche e abra novamente o terminal e teste:

```bash
git --version
```

---

### Erro ao ativar a venv no PowerShell

Se aparecer erro informando que a execução de scripts está desabilitada, execute:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Confirme com `S` ou `Y`.

Depois tente ativar a venv novamente:

```powershell
.\venv\Scripts\Activate
```

---

## Observação

Este projeto foi desenvolvido para fins acadêmicos e executa localmente por meio do servidor de desenvolvimento do Django.

A hospedagem em nuvem e integrações com APIs externas não fazem parte do escopo desta etapa do projeto