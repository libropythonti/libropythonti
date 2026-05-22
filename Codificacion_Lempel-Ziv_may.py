def inicio():
	texto = str(input('Digite mensaje:'))
    
	#*********Codificador***************************
	alfabeto = {"a":1, "A":2, "b":3, "B":4, "c":5, "C":6, "d":7, "D":8, "e":9, "E":10, "f":11, "F":12, "g":13, "G":14,"h":15,"H":16,
                "i":17,"I":18,"j":19,"J":20, "k":21,"K":22, "l":23,"L":24, "m":25,"M":26, "n":27,"N":28,"ñ":29,"Ñ":30,"o":31,"O":32,
                "p":33,"P":34, "q":35,"Q":36, "r":37,"R":38, "s":39,"S":40, "t":41,"T":42,"u":43, "U":44,"v":45,"V":46,"w":47,"W":48,
                "x":49,"X":50, "y":51,"Y":52, "z":53,"Z":54, " ":55}
    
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
	alfabetodec = {1:"a",2:"A", 3:"b",4:"B", 5:"c",6:"C", 7:"d",8:"D", 9:"e",10:"E",11:"f", 12:"F", 13:"g",14:"G",15:"h", 16:"H", 
                   17:"i",18:"I", 19:"j",20:"J", 21:"k",22:"K", 23:"l",24:"L", 25:"m",26:"M",27:"n",28:"N", 29:"ñ",30:"Ñ",
                   31:"o",32:"O",33:"p",34:"P", 35:"q",36:"Q", 37:"r",38:"R", 39:"s",40:"S", 41:"t",42:"T", 43:"u",44:"U",
                   45:"v",46:"V",47:"w", 48:"W", 49:"x",50:"X",51:"y", 52:"Y", 53:"z",54:"Z", 55:" "} 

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
    
    