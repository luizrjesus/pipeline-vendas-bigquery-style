CREATE TABLE dim_cliente AS SELECT ROW_NUMBER() OVER (ORDER BY cliente) sk_cliente, cliente FROM (SELECT DISTINCT cliente FROM stg_vendas);
CREATE TABLE dim_produto AS SELECT ROW_NUMBER() OVER (ORDER BY produto) sk_produto, produto, categoria FROM (SELECT DISTINCT produto,categoria FROM stg_vendas);
