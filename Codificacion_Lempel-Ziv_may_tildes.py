def inicio():
	texto = str(input('Digite mensaje:'))
    
	#*********Codificador***************************
	alfabeto = {"a":1,"A":2,"á":3,"b":4,"B":5,"c":6,"C":7,"d":8,"D":9,"e":10,"E":11,"é":12,"f":13,"F":14,"g":15,"G":16,"h":17,"H":18,
                "i":19,"I":20,"í":21,"j":22,"J":23,"k":24,"K":25,"l":26,"L":27,"m":28,"M":29,"n":30,"N":31,"ñ":32,"Ñ":33,"o":34,
                "O":35,"ó":36,"p":37,"P":38,"q":39,"Q":40,"r":41,"R":42,"s":43,"S":44,"t":45,"T":46,"u":47,"U":48,"ú":49,"v":50,
                "V":51,"w":52,"W":53,"x":54,"X":55,"y":56,"Y":57,"z":58,"Z":59," ":60}
    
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
	alfabetodec = {1:"a",2:"A",3:"á",4:"b",5:"B", 6:"c",7:"C", 8:"d",9:"D", 10:"e",11:"E",12:"é",13:"f",14:"F",15:"g",16:"G",17:"h",
                   18:"H",19:"i",20:"I",21:"í",22:"j",23:"J",24:"k",25:"K",26:"l",27:"L",28:"m",29:"M",30:"n",31:"N",32:"ñ",33:"Ñ",
                   34:"o",35:"O",36:"ó",37:"p",38:"P",39:"q",40:"Q",41:"r",42:"R",43:"s",44:"S",45:"t",46:"T",47:"u",48:"U",49:"ú",
                   50:"v",51:"V",52:"w",53:"W",54:"x",55:"X",56:"y",57:"Y",58:"z",59:"Z",60:" "} 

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
    
    