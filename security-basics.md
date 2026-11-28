# Conhecimento Base: Fundamentos de Segurança

> Usado pela skill `vulnerability-analysis` como referência conceitual para manter consistência terminológica nas análises.

## Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade**: uma falha ou fraqueza em um sistema, processo ou pessoa que pode ser explorada. Exemplo: uma query SQL construída por concatenação de entrada do usuário.
- **Ameaça**: um agente ou evento com potencial de explorar uma vulnerabilidade. Exemplo: um atacante automatizando tentativas de SQL Injection, ou até um erro humano acidental.
- **Risco**: a combinação entre a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto resultante. Risco = Vulnerabilidade × Ameaça × Impacto (conceitualmente).

Um sistema pode ter uma vulnerabilidade sem risco relevante se não houver ameaça plausível (ex.: uma falha em um sistema totalmente isolado, sem acesso externo) — mas isso raramente é garantido na prática, então vulnerabilidades devem ser tratadas por padrão.

## Tríade CIA (Confidencialidade, Integridade, Disponibilidade)

| Pilar | Definição | Exemplo de violação |
|---|---|---|
| **Confidencialidade** | Garantir que a informação só seja acessível a quem tem autorização | Vazamento de dados via SQL Injection |
| **Integridade** | Garantir que a informação não seja alterada de forma não autorizada | Atacante modifica registros no banco via injection |
| **Disponibilidade** | Garantir que sistemas e dados estejam acessíveis quando necessário | Ataque de negação de serviço (DoS), ransomware |

Toda análise de vulnerabilidade deve identificar **qual(is) pilar(es) da tríade** está(ão) em risco — isso ajuda a justificar a avaliação de impacto.

## OWASP Top 10 (categorias mais relevantes para este projeto)

- **A03:2021 — Injection** (inclui SQL Injection): ocorre quando entrada não confiável é interpretada como parte de um comando ou consulta.
- **A05:2021 — Security Misconfiguration**: configurações inseguras por padrão, serviços desnecessários expostos, permissões excessivas.
- **A07:2021 — Identification and Authentication Failures**: falhas em login, gestão de sessão, senhas fracas.

## MITRE ATT&CK (referência para análises)

Framework que cataloga táticas e técnicas usadas por atacantes reais. Algumas técnicas relevantes para os cenários deste projeto:

- **T1190 — Exploit Public-Facing Application**: exploração de uma aplicação exposta publicamente (ex.: SQL Injection em um formulário de login acessível pela internet).
- **T1552 — Unsecured Credentials**: credenciais expostas em código-fonte, arquivos de configuração ou variáveis de ambiente sem proteção adequada.

Ao citar o MITRE ATT&CK em uma análise, sempre explique o que a técnica significa — não basta citar o código (ex.: "T1190"), é preciso explicar o que ele representa no contexto da análise.

## Boas práticas gerais (para orientar correções)

- **Nunca confie em entrada do usuário**: valide, sanitize e, principalmente, use APIs seguras por padrão (ex.: consultas parametrizadas em vez de concatenação de strings).
- **Princípio do menor privilégio**: cada usuário, processo ou serviço deve ter apenas o acesso mínimo necessário para sua função.
- **Defesa em profundidade**: nenhuma camada de segurança sozinha é suficiente — combine validação de entrada, controle de acesso, monitoramento e resposta a incidentes.
- **Falhar de forma segura**: quando um sistema falha, ele deve falhar negando acesso por padrão, não concedendo.
- **Não exponha detalhes internos em mensagens de erro**: mensagens genéricas para o usuário final, logs detalhados apenas para a equipe técnica.
