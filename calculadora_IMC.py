# imc.py

def calcular_imc(peso, altura):
    """Calcula o valor numérico do IMC."""
    if altura <= 0:
        raise ValueError("A altura deve ser maior que zero.")
    return peso / (altura * altura)

def classificar_imc(peso, altura):
    """Classifica o IMC de acordo com a tabela da UERJ."""
    imc = calcular_imc(peso, altura)
    
    imc = round(imc, 1)
    
    if imc < 18.5:
        return "Magreza"
    elif 18.5 <= imc <= 24.9:
        return "Normal"
    elif 25.0 <= imc <= 29.9:
        return "Sobrepeso"
    elif 30.0 <= imc <= 34.9:
        return "Obesidade grau I"
    elif 35.0 <= imc <= 39.9:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"