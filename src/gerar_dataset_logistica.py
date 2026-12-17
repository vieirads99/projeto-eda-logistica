"""
Gerador de dataset sintético de logística (base de pedidos) - 100.000 linhas.
Simula um CSV exportado de um banco de dados, com problemas de qualidade
para praticar limpeza com Pandas e NumPy.
"""
from pathlib import Path

import numpy as np
import pandas as pd

# Raiz do repositório (este arquivo fica em src/)
RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "data" / "raw" / "pedidos_logistica.csv"

SEED = 42
N_TOTAL = 100_000
N_DUP = 1_000
N = N_TOTAL - N_DUP  # linhas únicas
rng = np.random.default_rng(SEED)

INICIO = pd.Timestamp("2026-01-01")
FIM = pd.Timestamp("2026-12-01")      # data do "export" (corte)
CORTE = FIM

# ---------------------------------------------------------------- cadastros
# (cidade, uf, lat, lon, peso_amostragem)
CIDADES = [
    ("São Paulo", "SP", -23.55, -46.63, 14), ("Campinas", "SP", -22.91, -47.06, 3),
    ("Santos", "SP", -23.96, -46.33, 1.5), ("Ribeirão Preto", "SP", -21.18, -47.81, 1.5),
    ("São José dos Campos", "SP", -23.22, -45.89, 1.5), ("Sorocaba", "SP", -23.50, -47.46, 1.5),
    ("Jundiaí", "SP", -23.19, -46.88, 1),
    ("Rio de Janeiro", "RJ", -22.91, -43.17, 8), ("Niterói", "RJ", -22.88, -43.10, 1),
    ("Campos dos Goytacazes", "RJ", -21.75, -41.32, 0.6),
    ("Belo Horizonte", "MG", -19.92, -43.94, 4.5), ("Uberlândia", "MG", -18.92, -48.28, 1.2),
    ("Juiz de Fora", "MG", -21.76, -43.35, 0.8), ("Contagem", "MG", -19.93, -44.05, 0.8),
    ("Vitória", "ES", -20.32, -40.34, 1.2),
    ("Curitiba", "PR", -25.43, -49.27, 3.5), ("Londrina", "PR", -23.31, -51.16, 1),
    ("Maringá", "PR", -23.42, -51.94, 0.8),
    ("Florianópolis", "SC", -27.60, -48.55, 1.5), ("Joinville", "SC", -26.30, -48.85, 1),
    ("Blumenau", "SC", -26.92, -49.07, 0.7),
    ("Porto Alegre", "RS", -30.03, -51.23, 3), ("Caxias do Sul", "RS", -29.17, -51.18, 0.8),
    ("Pelotas", "RS", -31.77, -52.34, 0.5),
    ("Brasília", "DF", -15.79, -47.88, 3), ("Goiânia", "GO", -16.68, -49.25, 2.2),
    ("Cuiabá", "MT", -15.60, -56.10, 1), ("Campo Grande", "MS", -20.47, -54.62, 1),
    ("Salvador", "BA", -12.97, -38.51, 3.5), ("Feira de Santana", "BA", -12.27, -38.97, 0.6),
    ("Recife", "PE", -8.05, -34.88, 2.5), ("Maceió", "AL", -9.67, -35.74, 1),
    ("Aracaju", "SE", -10.91, -37.07, 0.8), ("João Pessoa", "PB", -7.12, -34.86, 1),
    ("Natal", "RN", -5.79, -35.21, 1), ("Fortaleza", "CE", -3.73, -38.53, 3),
    ("Teresina", "PI", -5.09, -42.80, 0.9), ("São Luís", "MA", -2.53, -44.30, 1),
    ("Belém", "PA", -1.46, -48.50, 1.6), ("Manaus", "AM", -3.12, -60.02, 1.6),
    ("Macapá", "AP", 0.03, -51.07, 0.3), ("Boa Vista", "RR", 2.82, -60.67, 0.2),
    ("Rio Branco", "AC", -9.97, -67.81, 0.3), ("Porto Velho", "RO", -8.76, -63.90, 0.5),
    ("Palmas", "TO", -10.18, -48.33, 0.4),
]
cid_nome = np.array([c[0] for c in CIDADES])
cid_uf = np.array([c[1] for c in CIDADES])
cid_lat = np.array([c[2] for c in CIDADES])
cid_lon = np.array([c[3] for c in CIDADES])
cid_p = np.array([c[4] for c in CIDADES], dtype=float)
cid_p /= cid_p.sum()

# Centros de distribuição: (nome, lat, lon)
CDS = {
    "CD_SAO_PAULO": (-23.19, -46.88),
    "CD_MINAS": (-19.93, -44.05),
    "CD_NORDESTE": (-8.05, -34.88),
    "CD_SUL": (-25.43, -49.27),
}

# (produto, categoria, preco_base, peso_kg)
PRODUTOS = [
    ("Smartphone", "Eletrônicos", 2999.90, 0.45), ("Notebook", "Eletrônicos", 4599.00, 2.2),
    ("Tablet", "Eletrônicos", 1899.90, 0.7), ("Smart TV 50\"", "Eletrônicos", 2799.00, 14.5),
    ("Fone de Ouvido", "Acessórios", 249.90, 0.3), ("Smartwatch", "Acessórios", 899.00, 0.25),
    ("Teclado Mecânico", "Acessórios", 389.90, 1.0), ("Mouse Gamer", "Acessórios", 179.90, 0.2),
    ("Carregador Portátil", "Acessórios", 129.90, 0.35),
    ("Air Fryer", "Eletrodomésticos", 449.00, 5.2), ("Aspirador Robô", "Eletrodomésticos", 1299.00, 3.4),
    ("Cafeteira Elétrica", "Eletrodomésticos", 219.90, 2.1), ("Liquidificador", "Eletrodomésticos", 189.90, 3.0),
    ("Micro-ondas", "Eletrodomésticos", 689.00, 12.0),
    ("Luminária de Mesa", "Casa e Decoração", 119.90, 0.9), ("Jogo de Cama", "Casa e Decoração", 259.90, 1.8),
    ("Cadeira de Escritório", "Móveis", 749.00, 11.0), ("Mesa de Escritório", "Móveis", 599.00, 22.0),
    ("Tênis Esportivo", "Esporte", 349.90, 1.1), ("Bicicleta Ergométrica", "Esporte", 1499.00, 28.0),
    ("Livro Técnico", "Livros", 89.90, 0.6),
]
prod_nome = np.array([p[0] for p in PRODUTOS])
prod_cat = np.array([p[1] for p in PRODUTOS])
prod_preco = np.array([p[2] for p in PRODUTOS])
prod_peso = np.array([p[3] for p in PRODUTOS])
prod_p = np.array([8, 5, 3, 2, 10, 5, 5, 6, 6, 5, 2, 4, 4, 2, 4, 3, 2, 1.5, 5, 0.8, 6], dtype=float)
prod_p /= prod_p.sum()

# Transportadoras: nome -> (fator_preco, prob_atraso_extra)
TRANSP = {"PostaBR": (1.00, 0.12), "RotaCerta": (0.92, 0.10), "VeloLog": (0.95, 0.07),
          "Horizonte Express": (1.05, 0.08), "AeroLog Cargo": (1.30, 0.04), "TerraCargas": (0.88, 0.15)}
tr_nome = np.array(list(TRANSP))
tr_fator = np.array([v[0] for v in TRANSP.values()])
tr_atraso = np.array([v[1] for v in TRANSP.values()])
tr_p = np.array([0.30, 0.20, 0.18, 0.15, 0.10, 0.07])

TIPOS = np.array(["Econômico", "Padrão", "Expresso"])
tipo_fator = np.array([0.85, 1.0, 1.6])


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dphi, dl = p2 - p1, np.radians(lon2 - lon1)
    a = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


# ---------------------------------------------------------------- datas de compra
dias = pd.date_range(INICIO, FIM - pd.Timedelta(days=1), freq="D")
w = np.ones(len(dias))
w[dias.dayofweek >= 5] *= 0.8                                   # fim de semana mais fraco
w[(dias >= "2026-11-20") & (dias <= "2026-11-30")] *= 2.8       # Black Friday
w[(dias >= "2026-05-04") & (dias <= "2026-05-10")] *= 1.6       # Dia das Mães
w *= np.linspace(0.85, 1.25, len(dias))                         # crescimento ao longo do ano
w /= w.sum()
dia_idx = rng.choice(len(dias), size=N, p=w)
ph = np.array([1, .6, .4, .3, .3, .5, 1, 2, 3.5, 4.5, 5, 5, 5, 4.5, 4.5, 4.5, 4.5, 5, 5.5, 6.5, 7, 6, 4, 2.2])
horas = rng.choice(24, size=N, p=ph / ph.sum())
compra = (dias[dia_idx] + pd.to_timedelta(horas, unit="h")
          + pd.to_timedelta(rng.integers(0, 3600, size=N), unit="s"))
compra = pd.DatetimeIndex(np.sort(compra.values))               # IDs crescentes no tempo

# ---------------------------------------------------------------- pedido
ids = np.arange(100001, 100001 + N)
cliente = rng.integers(1, 32001, size=N)
pi = rng.choice(len(PRODUTOS), size=N, p=prod_p)
qtd = rng.choice([1, 2, 3, 4, 5, 6], size=N, p=[.60, .22, .09, .05, .025, .015])
promo = rng.choice([1.0, 0.95, 0.90, 0.85, 1.05], size=N, p=[.62, .14, .12, .06, .06])
preco = np.round(prod_preco[pi] * promo, 2)
preco = np.floor(preco) + 0.90  # preços terminados em ,90
peso = np.round(prod_peso[pi] * qtd * rng.uniform(1.08, 1.25, size=N), 2)

ci = rng.choice(len(CIDADES), size=N, p=cid_p)
dest_lat, dest_lon = cid_lat[ci], cid_lon[ci]

cd_nomes = np.array(list(CDS))
cd_lat = np.array([CDS[k][0] for k in cd_nomes])
cd_lon = np.array([CDS[k][1] for k in cd_nomes])
d_all = np.stack([haversine(la, lo, dest_lat, dest_lon) for la, lo in zip(cd_lat, cd_lon)], axis=1)
cd_idx = np.where(rng.random(N) < 0.75, d_all.argmin(axis=1), 0)  # 25% saem do CD principal
dist = d_all[np.arange(N), cd_idx]

ti = rng.choice(3, size=N, p=[.25, .60, .15])
tri = rng.choice(len(tr_nome), size=N, p=tr_p)
# AeroLog Cargo atende basicamente Expresso
mask_azul = tr_nome[tri] == "AeroLog Cargo"
ti[mask_azul] = rng.choice([1, 2], size=mask_azul.sum(), p=[.3, .7])

# frete
frete = (9 + 0.0045 * dist * np.maximum(peso, 0.5) ** 0.6 + 1.1 * peso) * tr_fator[tri] * tipo_fator[ti]
frete = np.round(frete * rng.uniform(0.93, 1.07, size=N), 2)
gratis = (preco * qtd > 1500) & (rng.random(N) < 0.55) | (rng.random(N) < 0.04)
frete = np.where(gratis, 0.0, frete)

# ---------------------------------------------------------------- datas logísticas
prazo = np.ceil(dist / 450).astype(int) + 2
prazo = np.where(ti == 0, prazo + 2, np.where(ti == 2, np.maximum((prazo * 0.6).round().astype(int), 1), prazo))
envio = compra + pd.to_timedelta(rng.integers(4, 73, size=N), unit="h")
prevista = (envio.normalize() + pd.to_timedelta(prazo, unit="D"))
extra = np.where(rng.random(N) < tr_atraso[tri], rng.integers(2, 7, size=N), 0)
dias_reais = np.maximum(1, prazo + np.round(rng.normal(0.0, 1.0, size=N)).astype(int) + extra)
real = envio + pd.to_timedelta(dias_reais, unit="D") + pd.to_timedelta(rng.integers(-6, 6, size=N), unit="h")

# status
status = np.full(N, "Entregue", dtype=object)
cancel = rng.random(N) < 0.04
parado = rng.random(N) < 0.006                  # pedidos antigos "esquecidos" como pendentes
status[(envio > CORTE)] = "Pendente"
status[(real > CORTE) & (envio <= CORTE)] = "Em Trânsito"
status[parado] = "Pendente"
status[cancel] = "Cancelado"

envio_s = pd.Series(envio)
real_s = pd.Series(real)
sem_envio = np.isin(status, ["Pendente", "Cancelado"])
envio_s[sem_envio] = pd.NaT
real_s[np.isin(status, ["Pendente", "Cancelado", "Em Trânsito"])] = pd.NaT
prev_s = pd.Series(prevista)
prev_s[status == "Cancelado"] = pd.NaT
# cancelados/pendentes sem transportadora definida em parte dos casos
transp = tr_nome[tri].astype(object)
transp[(status == "Cancelado") & (rng.random(N) < 0.7)] = None

# ---------------------------------------------------------------- DataFrame "limpo"
df = pd.DataFrame({
    "ID_Pedido": ids,
    "Data_Compra": pd.Series(compra).dt.strftime("%Y-%m-%d %H:%M:%S"),
    "Cliente_ID": cliente.astype(object),
    "Produto": prod_nome[pi],
    "Categoria": prod_cat[pi],
    "Quantidade": qtd.astype(object),
    "Preco_Unitario": preco.astype(object),
    "Centro_Distribuicao": cd_nomes[cd_idx],
    "Cidade_Destino": cid_nome[ci].astype(object),
    "UF_Destino": cid_uf[ci].astype(object),
    "Transportadora": transp,
    "Tipo_Frete": TIPOS[ti],
    "Peso_Kg": peso.astype(object),
    "Valor_Frete": frete.astype(object),
    "Data_Envio": envio_s.dt.strftime("%Y-%m-%d %H:%M:%S"),
    "Data_Entrega_Prevista": prev_s.dt.strftime("%Y-%m-%d"),
    "Data_Entrega_Real": real_s.dt.strftime("%Y-%m-%d %H:%M:%S"),
    "Status_Entrega": status,
})

# ---------------------------------------------------------------- injeção de problemas
def pick(frac, n=N):
    return rng.choice(n, size=int(round(frac * n)), replace=False)

# 1. Valores ausentes
df.loc[pick(0.015), "Quantidade"] = None
df.loc[pick(0.010), "Status_Entrega"] = None
df.loc[pick(0.004), "Cliente_ID"] = None
df.loc[pick(0.003), "Preco_Unitario"] = None
df.loc[pick(0.020), "Transportadora"] = None
df.loc[pick(0.015), "Peso_Kg"] = None
df.loc[pick(0.010), "Valor_Frete"] = None
df.loc[pick(0.003), "UF_Destino"] = None
df.loc[pick(0.002), "Cidade_Destino"] = None
df.loc[pick(0.004), "Data_Compra"] = None

# 2. Tipos incorretos / erros de digitação
i = pick(0.0008); df.loc[i, "Preco_Unitario"] = rng.choice(["valor_invalido", "N/D", "-", "abc"], size=len(i))
i = pick(0.0010)
df.loc[i, "Preco_Unitario"] = ["R$ " + f"{float(df.at[k, 'Preco_Unitario']):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
                               if df.at[k, "Preco_Unitario"] not in (None,) and not isinstance(df.at[k, "Preco_Unitario"], str)
                               and pd.notna(df.at[k, "Preco_Unitario"]) else df.at[k, "Preco_Unitario"] for k in i]
i = pick(0.0006); df.loc[i, "Cliente_ID"] = rng.choice(["N/A", "CLI_ERRO", "sem_cadastro", "000"], size=len(i))
i = pick(0.0006); df.loc[i, "Quantidade"] = rng.choice(["dois", "N/A", "1,0"], size=len(i))
i = pick(0.0008); df.loc[i, "Peso_Kg"] = rng.choice(["pesar", "N/D"], size=len(i))
i = pick(0.003)  # (desativado) antes gerava datas de compra em dd/mm/aaaa; sorteio mantido para preservar a semente

# 3. Inconsistências de texto (caixa, espaços, grafia)
i = pick(0.004); df.loc[i, "Status_Entrega"] = [str(s).upper() if isinstance(s, str) else s for s in df.loc[i, "Status_Entrega"]]
i = pick(0.003); df.loc[i, "Status_Entrega"] = [(" " + s + " ") if isinstance(s, str) else s for s in df.loc[i, "Status_Entrega"]]
i = pick(0.0010); df.loc[i, "Status_Entrega"] = rng.choice(["Entrege", "Entreguee", "Pendnete", "Cancelad0"], size=len(i))
i = pick(0.004); df.loc[i, "Transportadora"] = [s.upper() if isinstance(s, str) else s for s in df.loc[i, "Transportadora"]]
i = pick(0.003); df.loc[i, "Transportadora"] = [(s.lower() + " ") if isinstance(s, str) else s for s in df.loc[i, "Transportadora"]]
i = pick(0.004); df.loc[i, "Cidade_Destino"] = [(" " + s.lower()) if isinstance(s, str) else s for s in df.loc[i, "Cidade_Destino"]]
i = pick(0.003); df.loc[i, "Categoria"] = [s.lower() for s in df.loc[i, "Categoria"]]
i = pick(0.002); df.loc[i, "Produto"] = [s + " " for s in df.loc[i, "Produto"]]
i = pick(0.002); df.loc[i, "UF_Destino"] = [s.lower() if isinstance(s, str) else s for s in df.loc[i, "UF_Destino"]]

# 4. Outliers e valores impossíveis
i = pick(0.0006); df.loc[i, "Quantidade"] = rng.integers(50, 400, size=len(i))
i = pick(0.0004); df.loc[i, "Quantidade"] = rng.choice([0, -1, -3], size=len(i))
i = pick(0.0008)
df.loc[i, "Peso_Kg"] = [round(float(p) * rng.choice([100, 1000]), 2) if not isinstance(p, str) and pd.notna(p) else p
                        for p in df.loc[i, "Peso_Kg"]]
i = pick(0.0004); df.loc[i, "Peso_Kg"] = rng.choice([0, -2.5, -10], size=len(i))
i = pick(0.0008)
df.loc[i, "Valor_Frete"] = [round(float(v) * rng.choice([20, 50]), 2) if pd.notna(v) else v for v in df.loc[i, "Valor_Frete"]]
i = pick(0.0004); df.loc[i, "Valor_Frete"] = rng.choice([-15.9, -30.0], size=len(i))
i = pick(0.0006)
df.loc[i, "Preco_Unitario"] = [round(float(v) * rng.choice([10, 100]), 2) if isinstance(v, float) and pd.notna(v) else v
                               for v in df.loc[i, "Preco_Unitario"]]
# datas logicamente impossíveis: entrega real antes da compra
i = pick(0.001)
for k in i:
    if isinstance(df.at[k, "Data_Entrega_Real"], str) and isinstance(df.at[k, "Data_Compra"], str) and "/" not in df.at[k, "Data_Compra"]:
        df.at[k, "Data_Entrega_Real"] = (pd.Timestamp(df.at[k, "Data_Compra"]) - pd.Timedelta(days=int(rng.integers(1, 15)))).strftime("%Y-%m-%d %H:%M:%S")
# status "Entregue" sem data de entrega real
i = pick(0.0015)
mask = df.loc[i, "Status_Entrega"] == "Entregue"
df.loc[i[mask.values], "Data_Entrega_Real"] = None

# 5. Duplicatas exatas (duplo insert) - 1.000 linhas
orig = rng.choice(N, size=N_DUP, replace=False)
chave = np.arange(N, dtype=float)
adj = rng.random(N_DUP) < 0.7
chave_dup = np.where(adj, orig + 0.5, rng.uniform(0, N, size=N_DUP))
dup = df.iloc[orig].copy()
dup["_k"] = chave_dup
df["_k"] = chave
final = pd.concat([df, dup]).sort_values("_k", kind="stable").drop(columns="_k").reset_index(drop=True)

assert len(final) == N_TOTAL

# ---------------------------------------------------------------- formato NUMERIC(10,2) como em um export de banco
def fmt2(v):
    if isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, bool) and pd.notna(v):
        return f"{float(v):.2f}"
    return v

for col in ["Preco_Unitario", "Peso_Kg", "Valor_Frete"]:
    final[col] = final[col].map(fmt2)

# ---------------------------------------------------------------- exporta
SAIDA.parent.mkdir(parents=True, exist_ok=True)
final.to_csv(SAIDA, index=False, encoding="utf-8", lineterminator="\n", na_rep="")
print("OK:", final.shape, "->", SAIDA)
