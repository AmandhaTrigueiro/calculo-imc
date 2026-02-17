""""
Indice de massa corporal - O objetico foi desenvolver um algoritimo que calculo o (IMC).
O algoritimo solicita nome, peso e altura do usuario, calcula o IMC e com base nos resultado
informa a classificação.
"""

from decimal import Decimal

data = []
print('Informe os dados das pessoas para o cálculo do IMC')
num = 1

while True:
    name = input(f'Nome da {num}° pessoa:')
    if not name:
        break

    altura = input(f'Informe a altura {num}° do pessoa em cm :')
    if not altura:
        raise

    peso = input(f'Informe o peso {num}° da pessoa em cm :')
    if not peso:
        raise

    data.append({
        'nome' : name,
        'altura' : altura,
        'peso' : peso
    })
    num +=1

    for pessoa in data:
        imc = (
            Decimal(pessoa['peso']) /
            (Decimal(pessoa['altura'])/ 100*
             Decimal(pessoa['altura'])/100)
        )
        if imc <18.5:
            pessoa['Classificação'] = 'Abaixo do peso'
        elif imc <25:
            pessoa['Classificação'] = 'Peso normal'
        elif imc <30:
            pessoa['Classificação'] = 'Sobrepeso'
        elif imc <35:
            pessoa['Classificação'] = 'Obesidade I'
        elif imc <40:
            pessoa['Classificação'] = 'Obesidade II'
        else:
            pessoa['Classificação'] = 'Obesidade III'
        print(data)


