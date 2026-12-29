"""Pipeline local estilo BigQuery: staging -> dimensoes -> fato -> mart. Dados sinteticos."""
import sqlite3, random, datetime
random.seed(42)
con=sqlite3.connect(":memory:"); cur=con.cursor()
cur.execute("CREATE TABLE raw_vendas(id INTEGER, cliente TEXT, produto TEXT, categoria TEXT, data_venda TEXT, qtd INTEGER, preco REAL)")
cats=[("Teclado","Informatica",180),("Mouse","Informatica",90),("Cadeira","Moveis",650),("Monitor","Informatica",900),("Mesa","Moveis",720)]
rows=[]
for i in range(1,501):
    prod,cat,preco=random.choice(cats)
    rows.append((i,f"Cliente {random.randint(1,60)}",prod,cat,(datetime.date(2026,1,1)+datetime.timedelta(days=random.randint(0,330))).isoformat(),random.randint(1,3),preco))
rows+=rows[:5]  # duplicidades proposital p/ dedupe
cur.executemany("INSERT INTO raw_vendas VALUES (?,?,?,?,?,?,?)",rows)
for f in ["sql/01_staging.sql","sql/02_dimensoes.sql","sql/03_fato_vendas.sql","sql/04_mart_receita.sql"]:
    cur.executescript(open(f).read())
print("Mart receita (mes, categoria, pedidos, receita):")
for r in cur.execute("SELECT * FROM mart_receita ORDER BY mes,categoria LIMIT 12"): print(r)
print("Total receita:",cur.execute("SELECT ROUND(SUM(receita),2) FROM mart_receita").fetchone()[0])
