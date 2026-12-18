# Fundamentos de Cibersegurança

Este arquivo serve como base de consulta para o **DIO Agent** quando a conversa envolver análise de vulnerabilidades ou conceitos iniciais de segurança da informação.

## Vulnerabilidade, ameaça e risco

É comum confundir os três termos. Use estas definições diretas:

- **Vulnerabilidade:** uma fraqueza ou brecha em um sistema, código, configuração ou processo. *Exemplo: uma query SQL montada concatenando texto digitado pelo usuário.*
- **Ameaça:** o agente ou evento com potencial de explorar uma vulnerabilidade. *Exemplo: um atacante tentando injetar comandos SQL no formulário de login.*
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade e causar dano ao negócio ou ao ativo. Em termos práticos, avaliamos risco combinando **probabilidade** e **impacto**. *Exemplo: a mesma falha em um app local sem acesso externo tem risco menor do que em um sistema exposto na internet com dados reais.*

## Tríade CID (ou CIA, em inglês)

A segurança da informação protege três propriedades principais:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados tenham acesso à informação. *Quebra comum: vazamento de senhas ou dados pessoais.*
- **Integridade:** garantir que a informação não seja alterada ou destruída de forma indevida. *Quebra comum: invasor modificar saldos ou registros no banco de dados.*
- **Disponibilidade:** garantir que o sistema e os dados estejam acessíveis quando necessários. *Quebra comum: servidor fora do ar por ataque de negação de serviço (DDoS) ou falha crítica.*

## Matriz simples de risco (referência educacional)

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|-------------------------|-------|-------|------|---------|
| **Baixa** | Baixa | Baixa | Média | Alta |
| **Média** | Baixa | Média | Alta | Crítica |
| **Alta** | Média | Alta | Crítica | Crítica |

Use a matriz como guia de conversa, sempre ajustando ao contexto real do ambiente (exposição, controles existentes e sensibilidade dos dados).

## Boas práticas essenciais

- **Consultas parametrizadas:** nunca concatene entrada do usuário diretamente em comandos SQL. Use placeholders (`?`, `%s`, etc.) ou ORM.
- **Validação de entrada:** valide tipo, tamanho e formato de tudo que vem de fora do sistema.
- **Menor privilégio:** dê a cada usuário, conta de serviço ou aplicação apenas as permissões mínimas necessárias para funcionar.
- **Senhas seguras:** nunca armazene senhas em texto puro; use algoritmos de hash com salt (como `bcrypt` ou `argon2`).
- **Redução da superfície de ataque:** exponha apenas as portas e serviços estritamente necessários; proteja acessos administrativos (como SSH) com firewall e chaves em vez de senha.
- **Atualizações contínuas:** mantenha sistema operacional, pacotes e dependências atualizados para corrigir falhas conhecidas.
- **Defesa em profundidade:** não dependa de uma única barreira; combine código seguro, firewall, autenticação forte e logs de monitoramento.
