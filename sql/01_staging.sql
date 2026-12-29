-- Staging: dedupe por chave natural (no BigQuery: QUALIFY ROW_NUMBER() OVER (...) = 1)
CREATE TABLE stg_vendas AS
SELECT id, TRIM(cliente) AS cliente, produto, categoria, data_venda, qtd, preco, qtd*preco AS receita
FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY id ORDER BY data_venda) rn FROM raw_vendas)
WHERE rn=1 AND qtd>0 AND preco>0;
