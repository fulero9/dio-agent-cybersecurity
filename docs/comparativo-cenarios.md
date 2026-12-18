# Comparativo de Cenários (Melhoria Escolhida)

Como evolução do desafio, a skill [`vulnerability-analysis`](../skills/vulnerability-analysis/SKILL.md) inclui um **formato padronizado de fechamento** com impacto, probabilidade e severidade. Isso permite comparar casos diferentes de forma consistente.

Abaixo estão dois exemplos de laboratório usando exatamente a tabela definida na skill:

## Cenário 1: Login vulnerável no `app.py` (se exposto)

| Item | Avaliação |
|------|-----------|
| **Ativo / Cenário** | Aplicação Python local (`app.py`) de laboratório com função de login em SQLite |
| **Vulnerabilidade** | SQL Injection por concatenação direta de entrada na query SQL |
| **Referência (OWASP / MITRE)** | OWASP `A03:2021 - Injection` / MITRE ATT&CK `T1190` |
| **Tríade CID afetada** | Confidencialidade e Integridade |
| **Impacto** | Alto — permite bypass de autenticação e acesso indevido como administrador |
| **Probabilidade** | Alta (se exposto) / Baixa (apenas local) — exploração simples sem ferramentas complexas |
| **Severidade** | Crítica (se exposto) / Média (apenas laboratório local isolado) |
| **Mitigação prioritária** | Substituir concatenação por consultas parametrizadas (`?`) |
| **Como validar** | Reexecutar `app.py` e confirmar que `login(conn, "admin' --", "qualquer-coisa")` retorna `None` |

## Cenário 2: Servidor Ubuntu de laboratório exposto na internet

*(No atendimento real, o agente primeiro pergunta se é ambiente próprio, quais serviços estão abertos e se há firewall antes de chegar a esta tabela.)*

| Item | Avaliação |
|------|-----------|
| **Ativo / Cenário** | Servidor Ubuntu de laboratório com IP público, SSH aberto com senha e sem firewall configurado |
| **Vulnerabilidade** | Exposição desnecessária de serviço administrativo (SSH) com autenticação fraca |
| **Referência (OWASP / MITRE)** | MITRE ATT&CK `T1110 - Brute Force` / `T1133 - External Remote Services` |
| **Tríade CID afetada** | Confidencialidade, Integridade e Disponibilidade (risco de controle total do servidor) |
| **Impacto** | Alto — comprometimento do host permite acesso total e uso indevido da máquina |
| **Probabilidade** | Alta — portas SSH públicas recebem varreduras e tentativas automatizadas constantemente |
| **Severidade** | Crítica (mesmo em laboratório, exige isolamento ou contenção imediata) |
| **Mitigação prioritária** | Restringir acesso via firewall (ex.: UFW), desativar login SSH por senha e usar chaves SSH |
| **Como validar** | Conferir regras ativas do firewall e testar de fora que apenas portas autorizadas respondem e senhas são recusadas |
