def inicio():
	texto = str(input('Digite mensaje:'))
    
	#*********Codificador***************************
	alfabeto = {"a":1, "b":2, "c":3, "d":4, "e":5, "f":6, "g":7, "h":8, "i":9, "j":10, "k":11, "l":12, "m":13, "n":14,
    "ñ":15, "o":16, "p":17, "q":18, "r":19, "s":20, "t":21, "u":22, "v":23, "w":24, "x":25, "y":26, "z":27, " ":28}
    
	cadena = list(texto)
	comprimido = [] 
	decodificador = []
	i = 0	
	longitud = len(cadena)
	simbolo = cadena[i]
	while i != longitud-1:
		subcadena = cadena[i+1]
		if (simbolo+subcadena) in alfabeto:
			simbolo = simbolo + subcadena

		else:
			salida = alfabeto[simbolo]
			maximo = max(alfabeto.values())
			alfabeto[simbolo+subcadena] = maximo+1
			decodificador.append(salida)
			decodificador.append(simbolo+subcadena)
			simbolo = subcadena
            #print ("else")
			comprimido.append(salida)

		i = i + 1
	salida = alfabeto[simbolo]
	comprimido.append(salida)
	
	print ("comprimido = ", comprimido	)
	#print ("string = ", string)
	print ("Secuencia = ", decodificador)

	# *************Decodificador**********
	alfabetodec = {1:"a", 2:"b", 3:"c", 4:"d", 5:"e", 6:"f", 7:"g", 8:"h", 9:"i", 10:"j", 11:"k", 12:"l", 13:"m", 
    14:"n", 15:"ñ", 16:"o",17:"p", 18:"q", 19:"r", 20:"s", 21:"t", 22:"u", 23:"v", 24:"w", 25:"x", 26:"y", 27:"z", 28:" "} 

	simbolodec = 0
	longituddec = len(comprimido)
	j = 0
	recuperado = []
	while j != (longituddec):
		k = comprimido[j]
		entrada = alfabetodec[k]
		recuperado.append(entrada)
		if simbolodec != 0:
			maximodec = max(alfabetodec.keys())
			alfabetodec[maximodec+1] = simbolodec+entrada[0]
		simbolodec= entrada
		j = j + 1
	print ("\nRecuperado = "+ "".join(recuperado) )
	longitudoriginal = len(texto)
	longitudcomprimida = len(comprimido)
	valorcompresion = float(float(longitudoriginal)/float(longitudcomprimida))
	print ("Tasa de compresion = ", valorcompresion)
if __name__ == '__main__':
	inicio()
    
    