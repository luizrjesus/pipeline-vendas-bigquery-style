# Pipeline de Vendas — estilo BigQuery, rodando local

> Projeto de portfólio de **Luiz Ricardo de Jesus** — Analytics/Data Engineer.
> Demonstra, sem custo de nuvem, o mesmo desenho que uso no dia a dia com BigQuery: ingestão → staging → modelagem dimensional → marts → qualidade.

## O que tem aqui
- `sql/01_staging.sql` — limpeza, tipagem e deduplicação (padrão BigQuery: `QUALIFY ROW_NUMBER()`)
- `sql/02_dimensoes.sql` — dimensões cliente/produto (star schema)
- `sql/03_fato_vendas.sql` — fato com chaves substitutas e medidas
- `sql/04_mart_receita.sql` — mart de receita por mês/categoria com window functions
- `pipeline.py` — gera dados sintéticos, executa as camadas em SQLite e valida qualidade
- `tests_qualidade.py` — checagens: nulos em chave, duplicidade, receita negativa

## Como rodar
```bash
python3 pipeline.py && python3 tests_qualidade.py
```
Sem dependências externas (só biblioteca padrão). No BigQuery, troque SQLite por tabelas particionadas por `data_venda` e clusterizadas por `categoria`.

## Decisões que importam
1. **Idempotência**: reprocessar o dia não duplica fato (chave natural + dedupe).
2. **Qualidade antes do mart**: se a checagem falha, o mart não publica.
3. **SQL legível**: CTE nomeada por etapa — quem mantém depois agradece.

## Autor
Luiz Ricardo de Jesus — SQL avançado, BigQuery, Python (Pandas), DataOps, segmentação e enriquecimento de dados.
LinkedIn: https://www.linkedin.com/in/luiz-ricardo-de-jesus-65909025
