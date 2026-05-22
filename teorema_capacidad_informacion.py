import numpy as np
#===================Principal==================================     
def principal():
  ancho_banda_señal = int( (input ('Dígite ancho de banda de la señal en Khz:')))
  nro_codificaciones = int( (input ('Dígite número de bits de codificación:')))
  ancho_banda_canal = int( (input ('Dígite ancho de banda del canal en Khz:')))
  señal_ruido = int( (input ('Dígite la relación señal/ruido en dB:')))
  print("\n========================================================")
  frecuencia_muestreo= 2*(ancho_banda_señal*1000)
  print("Frecuencia de muestreo (Fs):",frecuencia_muestreo, "muestras/segundo")
  flujo_binario=frecuencia_muestreo*nro_codificaciones
  print("Flujo binario codificado (R):",flujo_binario, "bits/segundo")
  log_2=(np.log2(1+(pow(10,señal_ruido/10))))
  capacidad_canal=round((ancho_banda_canal*1000)*log_2,4)
  print("Capacidad del canal (C):",capacidad_canal, " bits/segundo")  
  print("\n========================================================")
  if(flujo_binario<capacidad_canal):
    print("\nComo el flujo binario es menor que la capacidad del canal")    
    print("Se tiene una comunicación sin errores")  
  if(flujo_binario==capacidad_canal):    
    print("\nComo el flujo binario es igual a la capacidad del canal")    
    print("Se tiene el caso ideal, porque se logra la máxima utilizacion del canal")    
  if(flujo_binario>capacidad_canal):
    print("\nComo el flujo binario es mayor que la capacidad del canal") 
    print("No se tiene una comunicación libre de errores")   
    ancho_de_banda_B=round((round((flujo_binario),0))/log_2,4)
    print("\tEl ancho de banda del canal recalculado es:",ancho_de_banda_B, " hertz")
    capacidad_canal=ancho_de_banda_B*log_2
    print("\tRecalculando la capacidad del canal (C):",round(capacidad_canal,2), " bps")
    eficiencia=round(flujo_binario/capacidad_canal,4)
    print("\tSe obtiene una eficiencia del canal de:",eficiencia)    
    #===================llamado a la función principal()===================
principal()  


