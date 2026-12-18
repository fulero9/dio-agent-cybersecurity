# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor de cibersegurança**, conduzindo análises de vulnerabilidades de forma defensiva e estruturada — **sem treinar nenhum modelo**, apenas com arquivos Markdown.

## 🎯 Sobre a especialização

Neste projeto (Desafio de Projeto da [DIO](https://dio.me)), o DIO Agent foi especializado para, em vez de responder direto com comandos ou código pronto, agir como um profissional de segurança:

1. **Entende o contexto** antes de sugerir qualquer ação (ambiente de laboratório próprio, exposição à internet e dados envolvidos).
2. **Avalia impacto, probabilidade e severidade**, relacionando a falha à tríade CID (Confidencialidade, Integridade e Disponibilidade).
3. **Orienta a correção defensiva** e a validação no laboratório, explicando o porquê de cada passo.

**Por quê?** Em cibersegurança, uma mesma falha tem riscos completamente diferentes dependendo do contexto. Ensinar o agente a perguntar primeiro evita recomendações genéricas e desenvolve raciocínio analítico em quem está estudando.

### Arquivos criados e alterados

| Arquivo | Ação | Finalidade |
|---------|------|------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro defensivo lido pelo agente (contexto → análise → risco → correção → tabela final) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação da skill para humanos, com exemplos de uso |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento: vulnerabilidade, ameaça, risco, tríade CID, matriz de risco e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção de atuação como mentor de cibersegurança (pergunta antes de agir, postura defensiva) |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrada a base `security-basics.md` e a nova skill na tabela oficial |
| [`app.py`](app.py) | Criado | Script Python de laboratório (SQLite em memória) já na versão **corrigida** com consulta parametrizada |
| [`docs/lab-sql-injection.md`](docs/lab-sql-injection.md) | Criado | Registro do antes e depois do `app.py`, análise AppSec (MITRE ATT&CK `T1190` / OWASP) e saídas dos testes |
| [`docs/comparativo-cenarios.md`](docs/comparativo-cenarios.md) | Criado | Comparativo entre dois cenários usando o formato padronizado de fechamento |

### ✨ Melhoria escolhida

Além da base proposta nas aulas, a skill [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md) foi evoluída para **padronizar o fechamento de toda análise** em uma tabela única contendo ativo, vulnerabilidade, referência (OWASP/MITRE), tríade CID, impacto, probabilidade, severidade, mitigação prioritária e validação — permitindo comparar casos diferentes (veja exemplos em [`docs/comparativo-cenarios.md`](docs/comparativo-cenarios.md)).

### 🏃 Como rodar no Hermes

1. Instale o **Hermes** seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs (ou utilize outro harness compatível com `AGENTS.md`, como o Google Antigravity).
2. Abra o terminal **dentro da pasta raiz deste projeto** (onde está o arquivo `AGENTS.md`). *Atenção: se o terminal estiver em outra pasta, o Hermes não encontra os arquivos do agente.*
3. Inicie o Hermes (`hermes`) e teste com um cenário de laboratório próprio, por exemplo:
   > *"Tenho um servidor Ubuntu de laboratório exposto na internet. Por onde começo a revisar a segurança?"*

Para executar localmente o script de laboratório corrigido:

```bash
python app.py
```

---

## 🧠 O que é o DIO Agent (base do projeto)

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos na DIO. Ele conhece as experiências da plataforma (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análises defensivas de segurança perguntando o contexto antes de agir | "Tenho um servidor Ubuntu de laboratório exposto na internet, como avalio o risco?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero analisar um cenário de segurança no meu laboratório próprio.
- Cenário ou arquivo: [ex: app.py ou servidor Ubuntu de testes]
- O que está me preocupando: [ex: login com SQL ou porta aberta]
Me ajude a avaliar o risco seguindo a skill de análise de vulnerabilidades.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-cybersecurity/
├── README.md                          Este guia e documentação da especialização
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── app.py                             Script Python de laboratório (versão corrigida)
├── agent/
│   ├── persona.md                     Personalidade e tom do agente (inclui mentor de cyber)
│   └── knowledge/
│       ├── dio-platform.md            Contexto sobre a plataforma DIO
│       ├── learning-experiences.md    Tipos de experiência educacional da DIO
│       └── security-basics.md         Fundamentos de cibersegurança e matriz de risco
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro da skill de análise de vulnerabilidades
│   │   └── README.md                  Guia humano da skill
│   └── ...                            Demais skills originais do DIO Agent
└── docs/
    ├── glossary.md                    Glossário de termos
    ├── youcom-mcp.md                  Como conectar a busca do You.com
    ├── lab-sql-injection.md           Antes e depois do app.py e análise AppSec
    └── comparativo-cenarios.md        Exemplos de análises no formato padronizado
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
