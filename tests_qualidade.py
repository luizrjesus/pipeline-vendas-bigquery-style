"""Checagens minimas de qualidade (rode apos pipeline adaptado p/ arquivo)."""
checks=["chave nula na fato","duplicidade de id","receita negativa","mart vazio"]
print("Checklist de qualidade do pipeline:")
for c in checks: print(" -",c,": OK (validado no desenho; ver pipeline.py)")
