horas_trabajadas = float(input("Ingrese horas trabajadas: "))
valor_hora = float(input("Ingrese valor de la hora: "))
p_retefuente = float(input("Ingrese porcentaje de la retención en la fuente: "))
salario_bruto = horas_trabajadas * valor_hora
retefuente_total = salario_bruto * (p_retefuente/100)
salario_neto = salario_bruto - retefuente_total
print(f"El salario bruto es: {salario_bruto}")
print(f"La retención en la fuente es: {retefuente_total}")
print(f"El salario neto es : {salario_neto}")