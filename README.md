# Tech Challenge Fase 1: NPS Preditivo

## Objetivo
Identificar quais fatores operacionais influenciam a satisfação dos clientes de um e-commerce e prever a nota de NPS antes da pesquisa, para agir de forma preventiva.

## Principais resultados
- O NPS é **-80**: 84% dos clientes são detratores.
- **Atraso** é o fator mais ligado à nota. A partir de 3 dias, 98% dos clientes são detratores.
- Reclamações, contatos e tempo de resolução vêm em seguida; o perfil do cliente quase não influencia.
- O modelo erra em média **1,3 ponto** no teste, contra 2,0 ao chutar sempre a média.

## Base de dados
`data/raw/desafio_nps_fase_1.csv`: 2.500 pedidos, um por cliente, com 19 colunas sobre cliente, pedido, logística, atendimento e satisfação. O alvo é `nps_score` (0 a 10).

Não há nulos nem duplicados. Foram sinalizados, sem exclusão, 121 pedidos com atraso maior que o tempo total de entrega e 35 com desconto maior que o valor do pedido.

## Metodologia
1. **Preparação:** validação da base e criação dos grupos de NPS. Como as notas têm decimais: detrator abaixo de 7, neutro de 7 a menos de 9 e promotor a partir de 9.
2. **EDA:** fatores críticos, ponto de ruptura e perfis de cliente.
3. **Modelo:** regressão linear para a nota e regressão logística para o risco de ser detrator, em dois momentos (na entrega e após o atendimento). Separação de 80/20 e validação cruzada em 5 partes no treino.
4. **Prevenção de vazamento:** `repeat_purchase_30d` e `csat_internal_score` não entram no modelo.

## Estrutura
```
data/raw/           base original
data/processed/     base tratada
notebooks/          01_eda.ipynb e 02_modelo.ipynb
src/preparacao.py   leitura, validação e preparação
models/             modelos treinados
reports/figures/    gráficos
```

## Como reproduzir
### No Google Colab
Abra o notebook e use **Ambiente de execução → Executar tudo**. A primeira célula baixa o projeto.

- Análise exploratória: [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/allanss0/FIAP-AIScientist-01/blob/main/notebooks/01_eda.ipynb)
- Modelo: [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/allanss0/FIAP-AIScientist-01/blob/main/notebooks/02_modelo.ipynb)

### No computador
Requer Python 3.14 (versão usada no desenvolvimento). No Windows:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python src/preparacao.py
.venv\Scripts\python -m nbconvert --to notebook --execute --inplace notebooks/01_eda.ipynb
.venv\Scripts\python -m nbconvert --to notebook --execute --inplace notebooks/02_modelo.ipynb
```

No Linux ou macOS, troque `.venv\Scripts\python` por `.venv/bin/python`.

## Limitações
Os resultados mostram associação, não causa. A base não tem datas, contém registros inconsistentes e traz uma única avaliação por cliente. O modelo serve para priorizar atendimentos, não para decidir sozinho.
