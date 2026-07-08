# 🎮 Steam Clone - Django

Clone funcional da plataforma **Steam**, desenvolvido como trabalho final da disciplina de **Desenvolvimento de Sistemas Web com Django**, utilizando a arquitetura **MVT (Model - View - Template)**.

O sistema permite o gerenciamento de jogos, bibliotecas, avaliações e diferentes perfis de usuários (Usuário Padrão, Desenvolvedor e Administrador), implementando autenticação, permissões, operações CRUD, filtros e dashboard.

---

# 📷 Funcionalidades

- ✅ Sistema de Login e Logout
- ✅ Cadastro de Jogos
- ✅ Edição e Exclusão de Jogos
- ✅ Biblioteca de Jogos
- ✅ Sistema de Avaliações
- ✅ Dashboard do Desenvolvedor
- ✅ Busca por Nome
- ✅ Filtro por Data de Aquisição
- ✅ Controle de Permissões
- ✅ Interface inspirada na Steam

---

# 🛠 Tecnologias Utilizadas

- Python 3
- Django
- SQLite3
- HTML5
- CSS3
- Bootstrap Icons

---

# 📥 Como executar o projeto

## 1. Clone o repositório

```bash
git clone https://github.com/Luan-tm-01/Steam_Django.git
```

---

## 2. Crie um ambiente virtual

### Windows

```bash
python -m venv venv
```

Ative:

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
```

Ative:

```bash
source venv/bin/activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 4. Execute as migrations

```bash
python manage.py migrate
```

---

## 5. Inicie o servidor

```bash
python manage.py runserver
```

---

## 6. Acesse o sistema

```
http://127.0.0.1:8000
```

---

# 👤 Contas de Demonstração

O projeto já acompanha um banco de dados SQLite preenchido com dados fictícios para facilitar os testes.

## 👨‍💻 Desenvolvedores

| Usuário | Senha |
|---------|--------|
| `dev1` | `dev1` |
| `dev2` | `dev2` |
| `dev3` | `dev3` |

---

## 👤 Usuários Padrão

| Usuário | Senha |
|---------|--------|
| `1user` | `1user` |
| `2user` | `2user` |
| `3user` | `3user` |

> Todas as contas são fictícias e foram criadas exclusivamente para demonstração do sistema.

---

# 📁 Estrutura das Funcionalidades

## 🏠 Home (`home.py`)

### `home`

- Exibe todos os jogos cadastrados.
- Permite busca por nome utilizando o parâmetro `?q=`.
- Página inicial inspirada na loja da Steam.

---

## 🎮 Jogos (`jogos.py`)

### `detalhar_jogo`

- Exibe todas as informações do jogo.
- Lista avaliações.
- Verifica se o jogo já pertence à biblioteca do usuário.
- Permite criar uma avaliação.

### `adicionar_jogo`

- Cadastra um novo jogo.
- Associa automaticamente o desenvolvedor ao usuário autenticado.

### `editar_jogo`

- Permite que apenas o desenvolvedor proprietário altere o jogo.

### `deletar_jogo`

- Remove um jogo do sistema.
- Disponível somente para seu desenvolvedor.

---

## 📚 Biblioteca (`biblioteca.py`)

### `listar`

- Lista todos os jogos da biblioteca.
- Busca por nome.
- Filtro por data de aquisição.

### `ler`

- Exibe os detalhes de um jogo adquirido.

### `adicionar`

- Adiciona um jogo à biblioteca.
- Impede duplicidade.

### `deletar`

- Remove um jogo da biblioteca após confirmação.

---

## ⭐ Avaliações (`avaliacao.py`)

### `editar_avaliacao`

- Permite ao usuário editar sua própria avaliação.

### `deletar_avaliacao`

- Remove uma avaliação.
- Redireciona o usuário conforme seu perfil.

---

## 📊 Dashboard do Desenvolvedor (`dev.py`)

### `dashboard_dev`

Exibe:

- Jogos publicados
- Quantidade de usuários que adquiriram seus jogos
- Lucro total obtido
- Avaliações recebidas

---

# 🔐 Controle de Permissões

### 👤 Usuário Padrão

- Visualizar jogos
- Adquirir jogos
- Visualizar biblioteca
- Criar, editar e excluir suas próprias avaliações

---

### 👨‍💻 Desenvolvedor

Possui todas as permissões do usuário padrão, além de:

- Publicar jogos
- Editar seus próprios jogos
- Excluir seus próprios jogos
- Visualizar Dashboard
- Acompanhar avaliações recebidas

---

# 🗃 Modelos

O sistema foi desenvolvido utilizando os seguintes modelos:

- Perfil
- Jogo
- Biblioteca
- Avaliação

Com relacionamentos entre usuários, jogos e avaliações.

---

# 🔎 Recursos Implementados

- CRUD completo
- Login e Logout
- Controle de permissões
- Dashboard
- Filtros
- Busca
- Relatórios
- Relacionamentos entre modelos
- Validações
- Templates com herança
- Interface inspirada na Steam

---
