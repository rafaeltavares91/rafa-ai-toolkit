# Personal AI Skills

Este é o lugar para registrar decisões de engenharia que quero reutilizar no Codex. As primeiras diretrizes são propostas extraídas de convenções do `order-platform` e do `KwehJobbie`. Revise as preferências antes de instalar. Os projetos de origem não precisam estar disponíveis para usar as skills.

| Skill | Ativação | Exemplo de pedido |
| --- | --- | --- |
| [java-best-practices](skills/java-best-practices/SKILL.md) | Automática ou explícita | Refatore este serviço Java para isolar o cálculo de prazo. |
| [java-testing-guidelines](skills/java-testing-guidelines/SKILL.md) | Automática ou explícita | Escreva testes para este endpoint Spring Boot. |
| [refine-skill](skills/refine-skill/SKILL.md) | Apenas explícita | `$refine-skill` Avalie se devemos adotar esta decisão em outros projetos. |

## Primeira revisão

1. Leia [estilo](skills/java-best-practices/references/coding-style.md) e [arquitetura](skills/java-best-practices/references/architecture.md). Avalie especialmente o uso de `var`, records e interfaces.
2. Confira [testes unitários](skills/java-testing-guidelines/references/unit-testing.md) e [integração](skills/java-testing-guidelines/references/integration-testing.md). Decida se o fluxo HTTP até o banco deve ser seu padrão em Spring.
3. Ajuste os arquivos e use os [cenários de avaliação](docs/maintaining-skills.md) antes de promover uma preferência para todos os projetos.

## Instalação pessoal

Execute na raiz do repositório com Bash, Python 3 e o validador da skill de sistema `skill-creator` do Codex. Para ler YAML, use PyYAML no Python ativo ou `uv`, que pode baixar a dependência.

```bash
./scripts/validate.sh
python3 scripts/test-install.py
```

Para experimentar apenas a manutenção manual, execute `./scripts/install.sh refine-skill`. Depois da revisão, instale as duas diretrizes com o comando abaixo.

```bash
./scripts/install.sh java-best-practices java-testing-guidelines
```

Sem argumentos, `./scripts/install.sh` instala todas as skills. O script cria links em `~/.agents/skills/`, preserva destinos ocupados e pode ser executado novamente. Mantenha este repositório no mesmo caminho. Alterações locais, mesmo sem commit, ficam disponíveis pelos links. Se uma skill não aparecer, reinicie o Codex.

Para desinstalar uma skill, confira o destino com `ls -l ~/.agents/skills/refine-skill`. Se for o link deste projeto, remova só o link com `unlink ~/.agents/skills/refine-skill`. Substitua o nome para as demais.

## Aprendizado

- [Como criar uma skill](docs/creating-skills.md)
- [Como revisar, testar e evoluir uma preferência](docs/maintaining-skills.md)
- [Documentação do Codex sobre skills](https://developers.openai.com/codex/skills/)
