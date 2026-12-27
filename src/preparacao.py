"""Leitura, validação e preparação da base de NPS."""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_BRUTO = RAIZ / "data" / "raw" / "desafio_nps_fase_1.csv"
CAMINHO_TRATADO = RAIZ / "data" / "processed" / "nps_tratado.csv"

ALVO = "nps_score"
IDENTIFICADORES = ["customer_id", "order_id"]
# Conhecidas tarde demais ou próximas demais do alvo: não entram no modelo.
VARIAVEIS_COM_VAZAMENTO = ["repeat_purchase_30d", "csat_internal_score"]


def classificar_nps(nota: pd.Series) -> pd.Series:
    """Detrator (<7), neutro (7 a <9) e promotor (>=9); as notas têm decimais."""
    return pd.cut(nota, [0, 7, 9, 10.01], right=False,
                  labels=["Detrator", "Neutro", "Promotor"])


def calcular_nps(nota: pd.Series) -> float:
    """NPS = % de promotores menos % de detratores."""
    return 100 * ((nota >= 9).mean() - (nota < 7).mean())


def preparar_dados(caminho: Path = CAMINHO_BRUTO) -> pd.DataFrame:
    """Lê o CSV, valida as regras básicas e cria as colunas de análise."""
    dados = pd.read_csv(caminho)

    # Falha cedo se uma nova versão do arquivo vier com problemas graves.
    if dados.isna().any().any():
        raise ValueError("A base contém valores nulos.")
    if dados["order_id"].duplicated().any():
        raise ValueError("A base contém pedidos duplicados.")
    if not dados[ALVO].between(0, 10).all():
        raise ValueError("Há notas de NPS fora da escala de 0 a 10.")

    # Inconsistências são sinalizadas, não apagadas: a causa é desconhecida.
    dados["atraso_maior_que_entrega"] = dados["delivery_delay_days"] > dados["delivery_time_days"]
    dados["desconto_maior_que_pedido"] = dados["discount_value"] > dados["order_value"]

    dados["grupo_nps"] = classificar_nps(dados[ALVO])
    dados["detrator"] = (dados[ALVO] < 7).astype(int)
    return dados


if __name__ == "__main__":
    base = preparar_dados()
    CAMINHO_TRATADO.parent.mkdir(parents=True, exist_ok=True)
    base.to_csv(CAMINHO_TRATADO, index=False)
    print(f"{len(base)} pedidos salvos em {CAMINHO_TRATADO.relative_to(RAIZ)}")
