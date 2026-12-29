CREATE TABLE fato_vendas AS
SELECT s.id, c.sk_cliente, p.sk_produto, s.data_venda, s.qtd, s.receita
FROM stg_vendas s JOIN dim_cliente c ON c.cliente=s.cliente JOIN dim_produto p ON p.produto=s.produto;
