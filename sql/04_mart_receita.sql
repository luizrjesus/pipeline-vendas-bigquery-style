CREATE TABLE mart_receita AS
SELECT substr(f.data_venda,1,7) mes, p.categoria, COUNT(*) pedidos, ROUND(SUM(f.receita),2) receita,
       ROUND(SUM(SUM(f.receita)) OVER (PARTITION BY p.categoria ORDER BY substr(f.data_venda,1,7)),2) receita_acumulada_categoria
FROM fato_vendas f JOIN dim_produto p ON p.sk_produto=f.sk_produto
GROUP BY mes,p.categoria;
