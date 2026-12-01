# Crimes contra o patrimônio nas RAs do DF, 2025

Projeto de estudo com pandas sobre os crimes contra o patrimônio (CCP) registrados em 2025 nas regiões administrativas do DF. Queria saber quais RAs concentram mais ocorrências e como isso muda ao longo do ano.

Os dados são da SSP-DF, da página [Dados DF, Regiões Administrativas e RISPs](https://www.ssp.df.gov.br/dados-por-regiao-administrativa). Baixei a planilha de 2025 do DF e a de cada uma das 33 RAs, que estão em `dados-2025/`. O CCP tem seis tipos de crime: roubo a transeunte, roubo de veículo, roubo em transporte coletivo, roubo em comércio, roubo em residência e furto em veículo. O furto a transeunte aparece em "Outros" nas planilhas das RAs, então ficou de fora.

## O que encontrei

Foram 16.239 ocorrências no ano. Brasília, Ceilândia e Taguatinga ficam com metade delas (50,7%), e as dez maiores RAs com 80,3%. Roubo a transeunte e furto em veículo somam 91,4% do total.

O perfil muda de uma RA para outra. Em Brasília, 72,1% são furtos em veículo. Em Ceilândia, 71,2% são roubos a transeunte.

Março foi o mês com mais ocorrências (1.635) e dezembro o com menos (1.140). Do primeiro para o segundo semestre a queda foi de 18,0%, e Paranoá caiu pela metade.

## Para rodar

```
pip install pandas openpyxl matplotlib jupyter
python junta_ssp.py dados-2025 ssp_2025.csv
```

O `junta_ssp.py` lê as planilhas e gera o `ssp_2025.csv`. A análise está no `main.ipynb`. Testei com Python 3.14 e pandas 3.1.

## Cuidados

Os números são contagens, sem considerar a população de cada RA. Brasília aparecer em primeiro não quer dizer que seja a mais perigosa. Tenho só 2025, então não consigo separar sazonalidade de tendência, e a própria SSP avisa que os dados podem ser revisados. Também não testei as causas das variações.
