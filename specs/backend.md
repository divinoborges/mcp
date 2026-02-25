# Especificações de Arquitetura — Backend

> **Instrução:** Preencha cada seção com as especificações reais da sua empresa.

## Framework e Linguagem

<!-- Ex: FastAPI + Python 3.12, NestJS + TypeScript, Spring Boot, etc. -->

## Estrutura de Pastas

```
src/
├── api/          # Rotas e controllers
├── services/     # Lógica de negócio
├── repositories/ # Acesso a dados
├── models/       # Modelos/entidades
├── schemas/      # DTOs e validação
├── core/         # Configurações, dependências
└── utils/        # Funções utilitárias
```

<!-- Adapte a estrutura acima para a realidade do projeto -->

## Arquitetura de Camadas

<!-- Descreva as camadas: controller → service → repository → banco -->

## Banco de Dados

<!-- SGBD utilizado, ORM/ODM, convenções de nomenclatura de tabelas/colunas -->

## Migrations

<!-- Ferramenta de migration, como criar e aplicar -->

## Autenticação e Autorização

<!-- JWT, OAuth2, RBAC, como proteger endpoints -->

## Validação de Dados

<!-- Biblioteca de validação, onde validar (entrada, saída) -->

## Tratamento de Erros

<!-- Padrão de resposta de erro, HTTP status codes, logging de erros -->

## Padrão de Response

```json
{
  "data": {},
  "message": "",
  "success": true
}
```

<!-- Adapte o padrão acima conforme o padrão real -->

## Paginação

<!-- Padrão de paginação: offset, cursor, parâmetros esperados -->

## Cache

<!-- Estratégia de cache: Redis, in-memory, TTL padrão -->

## Filas e Eventos

<!-- Broker utilizado, padrão de nomeação de tópicos/filas, como publicar/consumir -->

## Testes

<!-- Unitários, integração, e2e — ferramentas e o que deve ser coberto -->

## Variáveis de Ambiente

<!-- Quais variáveis são necessárias, onde documentar, como gerenciar secrets -->

## Convenções de Código

<!-- Linter, formatter, nomenclatura de funções/classes, padrão de commits -->
