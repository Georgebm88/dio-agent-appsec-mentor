# 🛡️ DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec Mentor)

> Projeto desenvolvido como desafio prático da trilha de **Cibersegurança / IA Aplicada** da [DIO](https://www.dio.me/), especializando o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um mentor de segurança de aplicações.

Este repositório parte do **DIO Agent** (harness Hermes) e acrescenta uma especialização completa em AppSec: o agente passa a conduzir uma análise de segurança como um profissional faria — entendendo o contexto, avaliando impacto/probabilidade/severidade e orientando a correção — em vez de apenas entregar uma resposta pronta.

---

## 📑 Sumário

- [A Especialização](#-a-especialização)
- [Arquivos Criados/Alterados](#-arquivos-criadosalterados)
- [Como Rodar](#-como-rodar)
- [Teste com Código Vulnerável](#-teste-com-código-vulnerável)
- [Melhoria Escolhida](#-melhoria-escolhida)
- [Evidências](#-evidências)
- [Estrutura do Repositório](#-estrutura-do-repositório)
- [Referências](#-referências)

---

## 🎯 A Especialização

Dei ao DIO Agent a especialização de **mentor de AppSec (Application Security)**, focada em **análise de vulnerabilidades**.

**Por quê**: a reação mais comum de um assistente de IA genérico a "encontre a falha nesse código" é responder direto com a correção. Um profissional de segurança sênior não faz isso — ele primeiro entende o contexto (é laboratório? está exposto? há dados sensíveis?), só então analisa a vulnerabilidade, explica o risco de forma estruturada e orienta a correção, validando-a depois. Ensinar essa postura ao agente — via arquivos de skill, conhecimento e persona, sem treinar nenhum modelo — foi o foco deste projeto.

## 📁 Arquivos Criados/Alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro que o agente segue: processo de análise, regras defensivas, formato padronizado de impacto/probabilidade/severidade |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para humanos: o que faz, por que foi escolhida, como testar |
| `agent/knowledge/security-basics.md` | Base conceitual: vulnerabilidade, ameaça, risco, tríade CIA, OWASP Top 10, MITRE ATT&CK, boas práticas |
| `agent/persona-trecho.md` | Trecho acrescentado ao `agent/persona.md` original do DIO Agent, ensinando-o a adotar a postura de mentor de AppSec |
| `agents-md-trecho.md` | Linha acrescentada à tabela de skills do `AGENTS.md` original, mapeando quando usar a skill |
| `examples/app_vulneravel.py` | Código de teste com login vulnerável a SQL Injection (string concatenada) |
| `examples/app_corrigido.py` | Mesmo código, corrigido com consulta parametrizada |

> Os arquivos `agent/persona-trecho.md` e `agents-md-trecho.md` contêm apenas os **trechos acrescentados** aos arquivos originais do repositório base (`agent/persona.md` e `AGENTS.md`), para deixar claro o que foi efetivamente modificado neste projeto.

## ▶️ Como Rodar

1. Clone o repositório base do DIO Agent:
   ```bash
   git clone https://github.com/digitalinnovationone/dio-agent.git
   cd dio-agent
   ```
2. Instale o Hermes conforme a documentação do README do repositório base.
3. Copie os arquivos deste projeto para dentro do repositório clonado, nos mesmos caminhos (`skills/vulnerability-analysis/`, `agent/knowledge/security-basics.md`), e aplique os trechos de `agent/persona-trecho.md` e `agents-md-trecho.md` aos arquivos originais `agent/persona.md` e `AGENTS.md`.
4. **Importante**: rode o Hermes com o terminal aberto **dentro da pasta do projeto** — se aberto em outro diretório, o agente não encontra os arquivos de skill/conhecimento.
   ```bash
   hermes
   ```
5. Converse com o agente pedindo a análise do código em `examples/app_vulneravel.py`.

## 🧪 Teste com Código Vulnerável

O arquivo `examples/app_vulneravel.py` contém uma função de login que monta a query SQL por concatenação direta da entrada do usuário — uma vulnerabilidade clássica de **SQL Injection** (OWASP A03:2021 / MITRE ATT&CK T1190).

**Prompt usado com o agente:**
> "Como especialista em AppSec, analise o arquivo `examples/app_vulneravel.py`, encontre a falha, explique como ela poderia ser explorada, cite a técnica correspondente do MITRE ATT&CK e reescreva o código de forma segura."

O agente, seguindo a skill, deve:
1. Perguntar o contexto (é código de laboratório? vai para produção?)
2. Identificar a concatenação de string na query como a causa raiz
3. Explicar como uma entrada como `admin' --` burlaria a verificação de senha
4. Citar MITRE ATT&CK T1190 (Exploit Public-Facing Application), explicando o que significa
5. Apresentar a tabela de impacto/probabilidade/severidade
6. Sugerir a correção com consulta parametrizada — comparável ao que está em `examples/app_corrigido.py`

Depois de aplicar a correção, pedi ao agente uma nova varredura, para confirmar que a tentativa de injection (`admin' --`) não burla mais o login.

## ✨ Melhoria Escolhida

Entre as sugestões da Expert Isadora, escolhi aprofundar o **formato padronizado de impacto/probabilidade/severidade** em toda análise (uma das "Ideias para Evoluir" propostas no desafio), para permitir comparar vulnerabilidades diferentes de forma consistente — isso está refletido diretamente na tabela definida no `SKILL.md`.

*(Adapte esta seção para a melhoria que você efetivamente implementar e testar.)*

## 📸 Evidências

Capturas de tela organizadas em `/images`:
- Análise do `app_vulneravel.py` pelo agente especializado
- Perguntas de contexto feitas pelo agente antes de sugerir correções
- (Opcional) A mesma pergunta feita a um chat genérico, para comparação

## 📁 Estrutura do Repositório

```
dio-agent-security/
├── README.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   └── persona-trecho.md
├── agents-md-trecho.md
├── examples/
│   ├── app_vulneravel.py
│   └── app_corrigido.py
└── images/
    └── (capturas de tela das evidências)
```

## 📚 Referências

- [Repositório base — DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/Top10/)
- [MITRE ATT&CK](https://attack.mitre.org/)

---

**Autor:** George
**Trilha:** Bootcamp DIO — Cibersegurança / IA Aplicada
