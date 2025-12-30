# SQL Alchemy

Este repositório contém estudos práticos sobre a biblioteca **SQLAlchemy**, explorando as duas principais abordagens para integração entre Python e bancos de dados relacionais: **ORM (Object-Relational Mapping)** e **Core**.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **SQLAlchemy**: Toolkit SQL e Mapeador Objeto-Relacional.
* **SQLite**: Utilizado em modo `:memory:` para execução rápida e volátil durante os testes.

---

## 📂 Estrutura do Projeto

O projeto é dividido em dois módulos principais:

### 1. SQLAlchemy ORM (`sqlAlchemyApplication.py`)
Nesta abordagem, o banco de dados é manipulado através de classes Python que representam tabelas.
* **Modelagem**: Definição das classes `User` (tabela `users_account`) e `Address` (tabela `address`).
* **Relacionamentos**: Configuração de relação 1:N com `relationship` e chaves estrangeiras (`ForeignKey`).
* **Operações**: Inserção de dados complexos com listas de objetos e consultas utilizando `scalars`, `join_from`, `order_by` e filtros `where`.
* **Integridade**: Uso de `cascade="all, delete-orphan"` para gerenciar registros filhos.

### 2. SQLAlchemy Core (`sqlAlchemyCoreApplication.py`)
Focado na manipulação da estrutura (schema) e comandos SQL de forma mais direta.
* **Definição de Schema**: Uso de objetos `Table` e `MetaData` para descrever tabelas como `user`, `user_prefs` e `financial_info`.
* **Inspeção**: Utilização da ferramenta `inspect` para listar tabelas e validar chaves primárias.
* **SQL Expression**: Execução de comandos através de `engine.connect()` e consultas via `text()`.

---

## 🚀 Como Executar

1.  **Instale a biblioteca necessária**:
    ```bash
    pip install sqlalchemy
    ```

2.  **Execute o exemplo ORM**:
    ```bash
    python sqlAlchemyApplication.py
    ```

3.  **Execute o exemplo Core**:
    ```bash
    python sqlAlchemyCoreApplication.py
    ```

---

## 📊 Conceitos Demonstrados

* **Mapeamento Declarativo**: Transformação de classes em tabelas.
* **Gerenciamento de Sessão**: Uso do objeto `Session` para controle de transações.
* **Agregações**: Uso de `func.count` para contagem de registros.
* **Metadados**: Organização e visualização da estrutura do banco através de `MetaData`.

---
> *Este projeto foi desenvolvido como material de estudo para consolidar conhecimentos em persistência de dados com Python. Curso do módulo Integrando Python com Banco de Dados Relacionais que faz parte do módulo da DIO do bootcamp Luizalabs - Back-end com Python (Luizalabs)*
