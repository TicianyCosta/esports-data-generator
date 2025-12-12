# 🏆 Esports Analytics: Do Python ao Power BI

> Um projeto End-to-End de Engenharia e Análise de Dados.

Este projeto simula um ecossistema competitivo de E-sports (League of Legends, CS2, Valorant, etc.) gerando dados via Python com lógica de negócio complexa e visualizando insights estratégicos no Power BI.

## 📊 O Resultado Final (Dashboard)

O objetivo final foi criar um painel tático para comparar o desempenho financeiro e competitivo das organizações.

![Dashboard Preview](assets/dashboard_preview.png)

### 🧠 Decisões de Negócio & KPIs
No Power BI, foquei em responder perguntas de negócio como: "Qual região tem o melhor ROI?" ou "Qual jogo é mais lucrativo?".

* **KPIs Principais:** Total de Premiação Acumulada (YTD), Win Rate por Organização, Distribuição de Tiers.
* **Modelagem:** Utilizei o esquema Estrela (Star Schema), relacionando a tabela fato (Torneios) com dimensões auxiliares.
* **DAX:** Criei medidas para cálculo de *Share of Wallet* (participação de premiação) e variação temporal (YoY).
* **Storytelling:** O layout foi pensado para ir do macro (Visão Global) ao micro (Detalhe por Time).

---

## 🛠️ Etapa 1: Engenharia de Dados (Python)

Como dados reais de e-sports são fragmentados, desenvolvi um **Gerador de Dados Sintéticos** (`main.py`) que cria um cenário realista para análise. Não é apenas `random`; existe uma **Regra de Negócio** aplicada:

1.  **Fator de Tier:** Times como *T1* ou *Team Liquid* possuem multiplicadores de vitória maiores que times menores.
2.  **Consistência Regional:** Um time da Europa (EU) compete majoritariamente em torneios da região ou Mundiais.
3.  **Economia Realista:** A premiação de um "Mundial de Dota 2" (aprox. $15M) é desproporcionalmente maior que um "Qualifier de Valorant", refletindo a realidade do mercado.

### Tecnologias Utilizadas
* **Python 3.12**
* **Pandas:** Manipulação e estruturação do DataFrame.
* **NumPy:** Geração estocástica e distribuições de probabilidade ponderada.
* **OpenPyXL:** Exportação otimizada para Excel (.xlsx).

---

## 🚀 Como Executar o Projeto

Se você quiser gerar novos dados ou testar o script localmente:

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/TicianyCosta/esports-data-generator.git](https://github.com/TicianyCosta/esports-data-generator.git)
    ```

2.  **Instale as dependências:**
    ```bash
    pip install pandas openpyxl numpy
    ```

3.  **Gere a massa de dados:**
    ```bash
    python main.py
    ```
    *Isso criará o arquivo `dataset_esports_v2.xlsx` na raiz do projeto, pronto para ser importado no Power BI.*

---

## 👨‍💻 Autor

Desenvolvido por **Ticiany Costa** para fins de estudo e portfólio em Dados.
* [LinkedIn](https://www.linkedin.com/in/ticiany-costa/)
* [Portfólio](https://ticianycosta.github.io/)