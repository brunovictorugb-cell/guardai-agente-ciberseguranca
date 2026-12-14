# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto final do **Bootcamp Santander — Cibersegurança do Zero à Prática (DIO)**.

O **GuardAI** é um **agente de IA especialista em segurança de aplicações (AppSec)**:
ele lê código, aponta vulnerabilidades e conduz o estudante pelo raciocínio de um
profissional de segurança, sugerindo correções. Parte-se do **DIO Agent** (agente de
estudos) e o personaliza para o foco de segurança.

---

## Conceitos
- **Agente de IA:** não só responde — executa tarefas e persegue um objetivo.
- **Harness (Hermes):** ambiente para "conversar" com o agente e testá-lo, rodando no
  **VS Code**, sem mexer direto no código interno do agente.
- **Estrutura do agente:**
  - **definição do agente** — missão, comportamento, conhecimentos e skills;
  - **knowledge** — base de conhecimento que o agente consulta;
  - **skills** — habilidades que o agente pode acionar (ex.: análise de vulnerabilidades).

## Como foi construído
1. **Clonar o projeto** da DIO e abrir no VS Code (o Hermes carrega o agente).
2. **Explorar a estrutura** (definição, knowledge, interface).
3. **Construir o especialista em AppSec:** pedir ao agente para **ler um arquivo de
   código e apontar os problemas**. No exemplo, ele identifica um **SQL Injection** e
   recomenda **queries parametrizadas**. Entra o conceito de **DevSecOps** (segurança
   acompanha todo o desenvolvimento, não só o fim).
4. **Criar uma extensão (skill) personalizada:** a skill `vulnerability-analysis`, com
   nome e descrição que ajudam o agente a saber **quando** usá-la.
5. **Ensinar fundamentos de segurança:** dar ao agente uma base de conhecimento e
   ajustar a **persona**, para responder sobre vulnerabilidades, riscos e boas práticas.

## Exemplo de análise (SQL Injection)
Veja em [`exemplos/`](./exemplos):
- [`login_vulneravel.py`](./exemplos/login_vulneravel.py) — monta a query concatenando a
  entrada do usuário (vulnerável a SQL Injection).
- [`login_corrigido.py`](./exemplos/login_corrigido.py) — usa **query parametrizada**, em
  que a entrada é tratada como **dado**, não como comando SQL.

É exatamente o tipo de problema → correção que o GuardAI aponta ao analisar o código.

## A skill de análise
Em [`skills/vulnerability-analysis/SKILL.md`](./skills/vulnerability-analysis/SKILL.md)
está a descrição da habilidade: objetivo, quando usar e o roteiro de análise que o
agente segue.

---
*Projeto educacional. Autor: Bruno Victor da Silva — Bootcamp Santander Cibersegurança / DIO.*
