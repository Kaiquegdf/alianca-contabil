# Aliança Contábil — Projeto Prático Integrado (Shark TADS 2.0)

Sistema web de gestão contábil e patrimonial desenvolvido para a disciplina de **Contabilidade** do curso de **Tecnologia em Análise e Desenvolvimento de Sistemas (TADS)** — **IFNMG Campus Teófilo Otoni** (Prof.ª Valéria Rosado Pinheiro).

- **Empresa Fictícia:** Aliança Tecnologia & Gestão Ltda.
- **Trilha:** Trilha A — Software de Gestão Contábil e Financeira
- **Integrante:** Kaique Ferreira Moreira

## Funcionalidades Implementadas
- **Plano de Contas (Unidades IV e V):** Pré-carregado com as 15 contas patrimoniais e de resultado padrão.
- **Partidas Dobradas e Trava de Balanceamento (Unidades VI e XII):** Bloqueio automático de lançamentos em que $\sum \text{Débitos} \neq \sum \text{Créditos}$.
- **Balanço Patrimonial e DRE (Unidades II, IV, VII e VIII):** Apuração automática de Ativo, Passivo, Patrimônio Líquido e Resultado Líquido.
- **Indicadores Financeiros e Razão (Unidades III, IX e XII):** Cálculo de Liquidez Corrente, Margem Líquida e extrato cronológico por conta.

## Como Executar
1. Importe o arquivo `schema.sql` em um banco MySQL/MariaDB ou SQLite.
2. Execute o motor contábil em Python (`python app.py`) com Python 3.10+ instalado:
   
```bash
   python app.py
