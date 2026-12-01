import re
import sys
from pathlib import Path

import pandas as pd

EIXOS = {1: "CVLI", 2: "CCP", 3: "OUTROS", 4: "PRODUTIVIDADE"}
NOMES = {
    "HOMICÍDIO CONSUMADO": "HOMICÍDIO",
    "FEMINICÍDIO CONSUMADO": "FEMINICÍDIO",
    "LATROCÍNIO (ROUBO SEG. MORTE)": "LATROCÍNIO",
    "LOCALIZAÇÃO DE VEÍCULO": "LOCALIZAÇÃO DE VEÍCULO FURTADO OU ROUBADO",
    "LOCALIZAÇÃO DE VEICULO FURTADO OU ROUBADO": "LOCALIZAÇÃO DE VEÍCULO FURTADO OU ROUBADO",
    "POSSE/PORTE DE ARMA": "POSSE/PORTE DE ARMA DE FOGO",
    "ROUBO EM COLETIVO": "ROUBO EM TRANSPORTE COLETIVO",
    "TENTATIVA DE LATROCINIO": "TENTATIVA DE LATROCÍNIO",
}
MESES = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]


def ler(caminho):
    bruto = pd.read_excel(caminho, header=None)
    cab = bruto.index[bruto.eq("JAN").any(axis=1)][0]
    meses = {c: MESES.index(v) + 1 for c, v in bruto.loc[cab].items() if v in MESES}
    jan = min(meses)
    nat, total = jan - 2, jan - 1

    celulas = [c.strip() for c in bruto.loc[:cab].stack().dropna().astype(str)]
    ano = int(re.search(r"(?:COMPARATIVO|HIST[ÓO]RICA)\D*(20\d\d)", "\n".join(celulas), re.I).group(1))
    i = next(i for i, c in enumerate(celulas) if c.startswith("BALANÇO CRIMINAL"))
    ra = celulas[i].split("•")[1] if "•" in celulas[i] else celulas[i + 1]
    ra = re.sub(r"^RA \w+ - ", "", ra.strip())

    fim = bruto.index[bruto[0].fillna("").str.startswith("Fonte")][0]
    d = bruto.loc[cab + 1 : fim - 1].dropna(how="all")
    soma = d[0].fillna("").str.contains("TOTAL", case=False)
    soma |= d[nat].fillna("").str.contains(r"^TOTAL|C\.V\.L\.I\.$", case=False)
    d = d[~soma]

    meta = pd.DataFrame({
        "ra": ra,
        "ano": ano,
        "eixo": d[0].ffill().str.extract(r"^(\d)")[0].astype(int).map(EIXOS),
        "tipo": d[1].ffill() if nat == 2 else "OCORRÊNCIA",
        "natureza": d[nat].ffill().str.upper().str.replace(r"\s*\*$", "", regex=True).str.strip().replace(NOMES),
    })
    valores = d[list(meses)].rename(columns=meses).fillna(0).astype(int)
    assert (valores.sum(axis=1) == d[total].astype(int)).all(), caminho

    return pd.concat([meta, valores], axis=1).melt(id_vars=list(meta.columns), var_name="mes", value_name="valor")


tabela = pd.concat([ler(a) for a in sorted(Path(sys.argv[1]).glob("*.xlsx"))], ignore_index=True)
tabela.to_csv(sys.argv[2], index=False)
print(tabela.shape)
print(tabela.head(8).to_string())
