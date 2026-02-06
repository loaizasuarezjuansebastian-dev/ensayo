def calcular_IMC(peso, altura):
    """Calcula el índice de masa corporal"""
    return peso / (altura ** 2)


def calcular_grasa_corporal(imc, edad, sexo):
    """Calcula el porcentaje de grasa corporal"""
    if sexo.lower() == "hombre":
        return (1.20 * imc) + (0.23 * edad) - 16.2
    else:
        return (1.20 * imc) + (0.23 * edad) - 5.4


def calcular_tmb(peso, altura, edad, sexo):
    """Calcula la tasa metabólica basal"""
    if sexo.lower() == "hombre":
        return 88.36 + (13.4 * peso) + (4.8 * altura * 100) - (5.7 * edad)
    else:
        return 447.6 + (9.2 * peso) + (3.1 * altura * 100) - (4.3 * edad)


def calcular_calorias_adelgazar(tmb, actividad):
    """Calcula las calorías diarias para adelgazar"""
   
    return (tmb * factores.get(actividad, 1.2)) - 500
