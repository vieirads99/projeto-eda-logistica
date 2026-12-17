# Análise Logística de um E-commerce com Python

Limpeza, engenharia de atributos e análise exploratória de **100 mil pedidos** de um e-commerce com rede logística própria, usando **Pandas, NumPy, Matplotlib e Seaborn**.

O projeto parte de uma base bruta, no estilo de uma exportação de banco de dados (com nulos, duplicatas, tipos errados, textos inconsistentes e outliers), e chega a indicadores de faturamento, prazos, pontualidade e custo de frete, com recomendações para a operação.

> **Aviso:** o dataset é **sintético**, gerado por script (`src/gerar_dataset_logistica.py`). As transportadoras são fictícias e os resultados **não representam nenhuma empresa real**. Alguns padrões (como a taxa de atraso parecida entre regiões) refletem as regras de geração dos dados.

## Principais resultados

| Indicador | Resultado |
|---|---|
| Faturamento líquido (sem cancelados) | **R$ 147,5 milhões** (70% em Eletrônicos) |
| Entregas no prazo / atrasadas | **63,1% / 36,9%**, com atraso médio de 1,9 dia |
| Frete sobre a receita | **1,06%** (Expresso: 1,65%, Econômico: 0,79%) |
| Novembro vs. média de jan a out | **1,9x** (Black Friday) |
| Pedidos pendentes há mais de 7 dias | **505** (R$ 856 mil retidos, 454 deles há mais de 30 dias) |

### O que mais chamou atenção

**1. A transportadora "mais rápida" estava enganando a análise.** A AeroLog Cargo tem o melhor lead time, mas 70% dos pedidos dela são Expresso, contra cerca de 15% nas demais. Comparando dentro do mesmo tipo de frete, a diferença quase some.

![Transportadoras](images/05_transportadoras.png)

**2. O frete Expresso custa 2,1x o Econômico e não entrega mais no prazo.** A pontualidade fica entre 62,7% e 63,9% nos três tipos de frete.

![Frete por tipo](images/07_frete_tipo.png)

**3. O atraso é um problema geral, e não regional.** A taxa de atraso varia pouco entre regiões (35% a 38%), e o prazo real fica de 0,3 a 0,4 dia acima do prometido em todas elas. Isso aponta para a calibragem do prazo prometido, mais do que para a troca de transportadora.

![Regiões](images/06_regioes.png)

**4. Picos de demanda.** O Dia das Mães e a Black Friday concentram as vendas, e novembro faturou 1,9x a média dos meses anteriores.

![Tendência de vendas](images/03_vendas_tendencia.png)

## Como a base foi tratada

A ordem foi **tipos → texto → duplicatas → nulos → outliers e inconsistências**. Cada decisão foi registrada em um log dentro do notebook.

| Etapa | Linhas / valores | Decisão |
|---|---|---|
| Registros no arquivo original | 100.000 | Ponto de partida |
| Duplicatas exatas removidas | 1.000 | Mesmo pedido gravado mais de uma vez |
| Sem data de compra, cliente, cidade ou UF | 1.319 | Removidas (não dá para inferir) |
| Quantidade imputada | 1.517 | Moda (1 unidade) |
| Preço, peso e frete imputados | 470 / 1.540 / 973 | Mediana por produto |
| Transportadora ausente | 4.677 | `Não informada` (majoritariamente cancelados) |
| Status ausente | 976 | Inferido pelas datas (acerto de 99,8% nas linhas que já tinham status) |
| Outliers e inconsistências | 621 | Removidos (0,64% da base) |
| **Base final** | **97.060** | **97,1% do arquivo original** |

Pontos de atenção na limpeza:

- **Nulos com significado:** `Data_Envio` e `Data_Entrega_*` ausentes em pedidos cancelados, pendentes ou em trânsito são esperados e foram **mantidos**.
- **Outliers com critério de negócio:** o preço é comparado com a mediana do próprio produto, e o peso é comparado **por unidade** (o peso do pedido cresce com a quantidade).
- **Coerência entre campos:** status que contradiz as datas (um `Pendente` com data de entrega, por exemplo) foi tratado como inconsistência.

## Perguntas de negócio respondidas

1. Faturamento total e por categoria
2. Top 5 produtos em quantidade e em receita
3. Evolução das vendas e efeito de datas sazonais
4. Distribuição dos pedidos por status
5. Percentual de entregas no prazo e atraso médio
6. Ranking de transportadoras (pontualidade, lead time e frete)
7. Regiões, UFs e cidades com maiores prazos e taxas de atraso
8. Custo do frete, percentual da receita e variação por tipo de frete
9. Desempenho dos centros de distribuição
10. Pedidos antigos ainda pendentes

## Estrutura do repositório

```
projeto-eda-logistica/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/pedidos_logistica.csv            # base bruta (100 mil linhas)
│   └── processed/pedidos_logistica_limpo.csv  # base tratada, gerada pelo notebook
├── notebooks/
│   └── projeto_eda_logistica.ipynb          # projeto completo, com saídas e gráficos
├── src/
│   └── gerar_dataset_logistica.py           # gerador do dataset sintético
└── images/                                  # gráficos exportados pelo notebook
```

## Como executar

```bash
git clone https://github.com/<seu-usuario>/projeto-eda-logistica.git
cd projeto-eda-logistica

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

jupyter lab notebooks/projeto_eda_logistica.ipynb
```

Para regenerar a base bruta (a semente é fixa, então o resultado é sempre o mesmo):

```bash
python src/gerar_dataset_logistica.py
```

Execute o notebook de cima para baixo (*Restart & Run All*). Ele lê `data/raw/`, grava a base tratada em `data/processed/` e os gráficos em `images/`.

## Limitações e próximos passos

- Dados sintéticos e transportadoras fictícias.
- Sem SLA de despacho e sem o custo real pago às transportadoras (o frete foi tratado como custo logístico).
- As diferenças entre transportadoras não passaram por teste estatístico.

Próximos passos: testes de significância, modelo de previsão de atraso, dashboard (Power BI ou Streamlit) e repetir o projeto com dados reais e SQL.

## Autor

**Julio Cesar Vieira** | [LinkedIn](https://www.linkedin.com/in/juliovieiraa/) | [GitHub](https://github.com/vieirads99)

Projeto desenvolvido para praticar análise de dados com Python. Licença [MIT](LICENSE).
