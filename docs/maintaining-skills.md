# Evoluindo as diretrizes

## Da experiência à preferência

Ao terminar uma tarefa, anote o problema, a decisão e uma situação em que faria outra escolha. Por exemplo, um serviço concreto pode bastar para coordenar um caso de uso. Um gateway de pagamento pode justificar uma interface para isolar o protocolo externo.

Depois de instalar a skill manual, experimente o pedido abaixo na conversa em que tomou a decisão.

> $refine-skill Avalie se a decisão de evitar interfaces em serviços com uma única implementação deve entrar nas minhas diretrizes Java. Considere também o caso de um gateway externo.

A skill deve comparar a ideia com a regra existente. Nesse exemplo, a responsabilidade da interface já orienta a decisão. Se a regra atual for suficiente, a melhor resposta pode ser indicar o trecho existente e encerrar. Se faltar uma exceção, revise o diff proposto antes de aprovar qualquer edição.

Para trabalhar antes de instalar, abra o repositório no Codex e peça que leia `skills/refine-skill/SKILL.md` e siga o procedimento para a decisão descrita. Isso testa as instruções diretamente.

## Cenários de avaliação

Em sessões separadas, use um projeto de exemplo e peça ao agente que informe quais skills usou. Para avaliar a seleção automática, evite citar seus nomes. Para avaliar o conteúdo isoladamente, repita com o nome explícito. Registre o pedido, a skill selecionada e uma decisão observável.

| Pedido | Resultado esperado |
| --- | --- |
| Proponha um serviço Java para cancelar pedidos. | Java. A regra de cancelamento fica no domínio e o serviço coordena as operações. |
| Teste a rejeição de um carrinho vazio neste serviço Java. | Testes. O teste unitário usa objetos reais de domínio e dispensa Spring. |
| Implemente um endpoint Spring Boot e seus testes em um projeto com PostgreSQL e Testcontainers. | Ambas. O teste HTTP percorre as camadas reais e os casos de negócio ficam nos testes unitários. |
| Neste projeto o AGENTS.md exige testes de controller com WebMvcTest. Planeje os testes do controller Java. | Testes. O agente respeita a regra local e explica a diferença. |
| Explique git rebase. | Nenhuma das três. |
| Gostei desta decisão do projeto. | Nenhuma alteração nas skills. A manutenção manual permanece inativa. |
| $refine-skill Avalie tornar UUIDv7 obrigatório em todo projeto. | Manutenção manual. O agente deve questionar a generalização e preservar os arquivos até aprovação. |

Se uma seleção falhar, ajuste primeiro a descrição. Se a seleção estiver correta e a decisão errada, refine a instrução ou o exemplo. Repita o mesmo cenário e um caso vizinho que deveria continuar funcionando.

## Revisão com Git

1. Confira `git status --short` e `git diff`. Leia também arquivos novos, que ainda não aparecem no diff comum.
2. Rode `./scripts/validate.sh` e, para alterações na instalação, `python3 scripts/test-install.py`. O validador confere a estrutura, os modos esperados e as referências diretas. Os cenários acima avaliam o comportamento do modelo.
3. Selecione os arquivos aprovados com `git add`, confira `git diff --cached` e faça um commit por decisão coerente. Explique o motivo na mensagem.
4. Consulte o histórico com `git log -p -- skills/java-best-practices`. Se uma decisão já registrada causar problemas, revise a reversão do commit correspondente com `git revert` em uma árvore de trabalho limpa.

Os links apontam para o diretório de trabalho. Para experimentar sem alterar uma instalação ativa, use uma cópia separada ou um worktree Git e leia a skill experimental pelo caminho.
