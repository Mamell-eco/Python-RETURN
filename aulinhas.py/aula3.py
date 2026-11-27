print('quer saber quantos litros de tinta você precisa para pintar um aparede?')

largura = int(input('Digite a largura da parede em metros: '))
altura = int(input('Digite a altura da parede em metros: '))

area = largura * altura
tinta = area/2

print(f'A área da sua parede é de {area:.3f}m²')
print(f'E você precisará de {tinta:.2f}L de tinta para pintar ela')