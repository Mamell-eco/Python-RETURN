str = ('Curso em Vídeo Python')

# Esses 2 pontos servem pra "fatiamento", o número após ele é pra contar QUANTAS CASAS ele irá PULAR
# a partir do quinto item
print(str[5::3])

# Esse quer dizer apenas para ele iniciar do quinto elemento e ir até o final
# Você pode além disso colocar um número negativo, que fará ele contar de trás pra frente
# Ou colocar um número no final, colocando um limite até onde ele irá contar
print(str[5:])

# ANÁLISE

# Esse é pra contar quantos caracteres tem na str, incluindo espaços
count = len(str)
print(count)

# Contamos quantas vezes uma letra aparece na str, nesse caso a letra "o"
letra = str.count('o')
print(letra)

# Esse comando serve para procurar o NÚMERO da POSIÇÃO de uma letra na str, nesse caso a letra "o"
achar = str.find('o')
print(achar)

# Se sim, retorna true, se não, retorna false
question = "Curso" in str
print(question)

# TRANSFORMAÇÃO

# Como diz o próprio nome, ele serve para substituir uma palavra por outra
# sendo a segunda a substituição da primeira
substituir = str.replace('Python', 'Android')
print(substituir)

# Deixa tudo maiúsculo
# Upper é um método, por isso precisa dos parênteses no final, mesmo que não tenha nada dentro
maiusculo = str.upper()
print(maiusculo)

# Só o contrário do upper
minusculo = str.lower()
print(minusculo)

# Só vai deixar o PRIMEIRO caracter em maiúsculo
capitalismo = str.capitalize()
print(capitalismo)

# Transforma TODAS PRIMEIRAS LETRAS em maiúsculas
Titulo = str.title()
print(Titulo)

str2 = "   Aprenda Python  "

# Esse comando serve para remover os espaços inúteis no COMEÇO e no FINAL da str
remover_inutilidade = str2.strip()
print(remover_inutilidade)

direita = str2.rstrip()
print(direita)

esquerda = str2.lstrip()
print(esquerda) 

# DIVISÃO
 
str3 = "Curso em Vídeo Python"

# Gera uma LISTA com todas as palavras da str, separadas por espaço
dividir = str3.split()
print(dividir)
# Se você quiser, você pode também fazer da seguinte maneira:
# print(dividir[0])
# Ou seja, isso vai mostrar apenas o primeiro item da lista, que é a palavra "Curso"

# Se quiser também, pode fazer:
# print(dividir[0][3])
# Que, dentro daquele item da lista, ele vai mmostrar o terceiro caracter

juntar = '-'.join(str3)
print(juntar)