from calculadora_IMC import calcular_imc, classificar_imc

print("=== BEM-VINDO À CALCULADORA DE IMC ===")

peso_digitado = float(input("Digite o seu peso em kg (ex: 70.5): "))
altura_digitada = float(input("Digite a sua altura em metros (ex: 1.75): "))
valor_imc = calcular_imc(peso_digitado, altura_digitada)
classificacao = classificar_imc(peso_digitado, altura_digitada)

print("\n--- RESULTADO ---")
print(f"Seu IMC exato é: {valor_imc:.1f}") 
print(f"Classificação: {classificacao}")
print("======================================")