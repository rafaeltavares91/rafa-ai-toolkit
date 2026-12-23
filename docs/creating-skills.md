# Criando uma skill

Comece por uma decisão que você precisou repetir. Escreva dois pedidos que deveriam ativar a skill e um pedido parecido que deveria ficar de fora. Se a mudança apenas esclarece uma decisão existente, edite a referência correspondente.

## Exemplo de criação

Para experimentar uma revisão manual de consultas SQL, crie `skills/review-sql/SKILL.md` com uma instrução pequena e verificável.

```markdown
---
name: review-sql
description: Review a SQL query for incorrect row counts and joins when explicitly requested.
---

Identify the intended unit of each result row. Check whether a join can multiply rows or discard unmatched records. Show a minimal example where the result changes. Leave the query unchanged unless asked to edit it.
```

O nome precisa coincidir com a pasta. A descrição ajuda o agente a selecionar a skill. O corpo orienta o trabalho após a seleção. Para detalhes usados apenas em alguns casos, crie um arquivo em `references/` e indique no corpo quando consultá-lo.

Configure `skills/review-sql/agents/openai.yaml` para o modo manual.

```yaml
interface:
  display_name: "Review SQL"
  short_description: "Check SQL joins and result cardinality"
  default_prompt: "Use $review-sql to check the joins in this query."
policy:
  allow_implicit_invocation: false
```

Inclua `review-sql` no conjunto `manual` de `scripts/validate.sh` para proteger essa escolha. Para uma skill automática, use `true`, descreva quando ela se aplica e deixe o nome fora desse conjunto. A seleção automática depende do pedido e do contexto. A invocação explícita continua disponível nos dois modos.

## Experimento

Rode `./scripts/validate.sh`. Instale apenas a nova skill quando quiser experimentá-la. Compare os pedidos “Explique este JOIN” e “$review-sql Verifique se este JOIN duplica pedidos”. No segundo caso, procure um exemplo com dois itens no mesmo pedido. Verifique se a explicação distingue linhas de itens de linhas de pedidos.

Registre a nova skill no catálogo e acrescente um cenário que permita detectar regressões.
