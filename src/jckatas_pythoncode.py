"""
Proyecto: Katas Python - Data Analytics
Autor: Jovic
Descripción: Resolución de ejercicios básicos de Python orientados a análisis de datos.
"""
import sys
sys.version

from functools import reduce

# ==================================================
# Kata 1 – Frecuencia de letras
# Enunciado:
# Escribe una función que reciba una cadena de texto como parámetro 
# y devuelva un diccionario con las frecuencias de cada letra,
# ignorando espacios.
# ==================================================

#1 : conteo `pr letras`
def texto_frecuencias(cadena:str):
    """
    Calcula la frecuencia de cada letra en una cadena de texto, ignorando espacios.

    Parámetros:
    cadena (str) : texto donde se cuentan las letras

    Retorna:
    dict : diccionario con claves como letras y valores como frecuencia
    """
    conteo={}
    for letra in cadena:
        if letra !=' ':
            if letra in conteo:
                conteo[letra]+=1
            else:
                conteo[letra]=1
    return conteo
#1 test
print('#1 test:',texto_frecuencias('hola amigos'))# opcion 1 letras comprimido


# ==================================================
# Kata 2 – Map() y listas
# Enunciado:2. Dada una lista de números, obtén una nueva lista con el
# doble de cada valor. Usa la función map().
# ==================================================

#2 iterando sobre listas usando map()

lista=[4,6,7,9,20,22,34,56]
lista_doble_valor=list(map(lambda x:x*2,lista))

#2 test
print('#2 test:',lista_doble_valor)

# ==================================================
# Kata 3  - funcion con in , list , append 
# **Enunciado:3. Escribe una función que tome una lista de palabras y una
#  palabra objetivo como parámetros. La función debe devolver una lista con
#  todas las palabras de la lista original que contengan la palabra objetivo.
# ==================================================

#3 Uso de in , list , append
def list_contains(palabras:list,palabra:str):
    """
    Evalúa el los elementos del listado que contienen la palabra definida en 
    los parámetros

    Parámetros:
    palabras (list) : listado con elementos a evaluar
    palabra (str): texto a buscar en los elementos
    Retorna:
    list : con los elementos de la lista inicial que contienen 'palabra'
    """
    listado_final=[]
    for item in palabras:
        if palabra in item:
            listado_final.append(item)
    return listado_final

#3 test
test_listado=['el mundo','caritas','fichas','fichitas','google','googlitas','las titas']
buscar='itas'
print('#3 test:',list_contains(test_listado,buscar))

# ==================================================
# Kata 4  - funcion, map() y lambda
# **Enunciado:4. Genera una función que calcule la diferencia entre los valores
#  de dos listas. Usa la función map()
# ==================================================

#4 funciones con map()con dos inputs y lambda para restas
def resta_listas(minuendos:list, sustraendos:list):
    '''
   Itera sobre dos listas diferentes con  misma cantidad de elementos o en su defecto 
   solo itera hasta el máximo de la lista más pequeña acorde con uso de map().

    Parámetros:
    minuendos (list) : listado con minuendos, máximo numero de restas a evaluar y guardar.
    sustraendos (str): listado con sustraendos. 
    Retorna:
    list : con los resultados de minuendos - sustraendos
    '''

    resultados=list(map(lambda x,y:x-y,minuendos,sustraendos))
    return resultados

#4 test

lista1=[9,56,23,45,6]
lista2=[3,5,5]
print('#4 test:',resta_listas(lista1,lista2))


# ==================================================
# Kata  - 
# **Enunciado: 5. Ecribe una función que tome una lista de números como
#  parámetro y un valor opcional nota_aprobado, que por defecto es 5.
#  La función debe calcular la media de los números en la lista y determinar
#  si la media es mayor o igual que nota aprobado. Si es así, el estado será
#  "aprobado", de lo contrario, será "suspenso".
#  La función debe devolver una tupla que contenga la media y el estado. 
# ==================================================

#5 funcion con list, tuple, valor por defecto en parámetro y round
    
def media_estado(notas:list,nota_aprobado=5):
    '''
    Calcula la media de un listado de notas y evalua estado 
    de Aprobado o Suspenso, siendo el valor por defecto 5 para aprobar.

    Parámetros:
    notas(list): listado de numeros a evaluar
    nota_aprobado(float): nota referencia es 5 por defecto, salvo que se proporcione otro valor

    Retorna:
    list : con los resultados de minuendos - sustraendos
    '''
    media=sum(notas)/len(notas)
    if media>nota_aprobado:
        estado='aprobado'
    else:
        estado='suspenso'
    return (round(media,2),estado)

#5 test
notas_juan=[5,7,5.2,4.6,9,0,1]
print('#5 test:',media_estado(notas_juan,5))


# ==================================================
# Kata  - 
# **Enunciado: 6. Escribe una función que calcule el factorial de un número
# de manera recursiva. 
# ==================================================

#6 Uso de For y range para secuencia de números y functools.reduce para factorial.

def factorial(numero:int):
        '''
    cáculo de factorial, generando listado de números y multiplicando los mismos

    Parámetros:
    número (int): numero del que se desea calcular el factorial
    
    Retorna:
    int : resultado del factorial
    '''
        numeros=[]
        for elemento in range(1,numero+1,1):
            numeros.append(elemento)
        
        resultado=reduce(lambda x,y:x*y,numeros)
        
        return resultado

#6 test
numero=3
print('#6 test:','factorial de',numero,' es ',factorial(numero))

# ==================================================
# Kata  - 
# **Enunciado: 7. Genera una función que convierta una lista de tuplas a una lista de strings.
#  Usa la función map() 
# ==================================================

#7  :Uso map() dentro de una función para trabajar tuplas dentro de listas. 
#Consideración:Se interpreta que cada tupla se convierte en un único string, ya que map() aplica transformaciones uno a uno.

def listtuplas_to_liststrings2(listtuplas:list):
    '''
    Función que permite crear un string por cada tupla del listado y devuelve un listado de strings. 
    
    Parámetros:
    listtuplas (list): un listado de tuplas.
    
    Retorna:
    list: listado de varios strings

    '''
    listastring=list(map(lambda x:' '.join(x),listtuplas))
    return listastring


# 7 test - funcion a usar final listtuplas_to_liststrings2

ejemplo =[('esp','hola'),('eng','hello'),('fr','bonjour')]
print('#7.2 test:',listtuplas_to_liststrings2(ejemplo))

# ==================================================
# Kata  - 
# **Enunciado: 8. Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones
# de manera adecuada. Asegúrate de mostrar un mensaje indicando si la división fue exitosa o no.
# ==================================================

#8  control de flujos, ZeroDivision, manejo de errores
#Si el usuario ingresa valor no valido, hay que volver a ejecutar el programa. 
try:
    try:
        entrada=input(('# test 8.1: Proporciona primer número, dividendo para la division :'))
        if entrada == "":
            raise TypeError("# test 8.2:Ejecución cancelada por el usuario, vuelvelo a intentar")
        numerador=float(entrada)
        print('tu dividendo es:',numerador)
        
    except ValueError:
        print('#8.1 test:dividendo no valido, vuelva a ejecutar ingresando un número entero o decimal, no se admite texto, vuelvelo a intentar:')

    try:
        entrada2=input('#8.1 test:Proporciona segundo número, divisor para la division :')
        if entrada2 == "":
            raise TypeError("#8.2 test:Ejecución cancelada por el usuario")
        denominador=float(entrada2)
        if denominador==0:
            denominador=float(input('#8.1 test :inténtalo nuevamente, proporcionando un divisor diferente de cero :'))
        print('tu divisor es:',denominador)
        
    except ValueError:
        print('#8.1 test :Para divisor,ingrese un valor sea número entero o decimal, no se admite texto :')
    
    try:
#8.1 test 
        print('#8. test Opc1 : La división entre:',numerador,'/',denominador,' es:',round(numerador/denominador,3))
    except ZeroDivisionError:
            print('# 8.1 test:Error, no divisible entre 0. \nVuelve  a ejecutar programa proporcionando valor válido.')  
            #no usamos except ZeroDivisionError ya que esperamos tener los denominadores correctos antes de operar.
except TypeError:
        print('usuario detuvo programa, vuelve a ejecutarlo')

#8 Opc2: Función, Control de Flujo,break, while y manejo de errores.

def input_numero(ms_parausuario,esvalido_cero=True):
    '''
    Función que solicita a usuario que ingrese numero, brindando opcion de proporcionar un mensaje que oriente el uso del mismo
        while True
        ├─ try
        │   ├─ pedir input
        │   ├─ si input 'vacio' salir de función
        │   ├─ convertir a float
        │   ├─ if valor no permitido
        │   │    └─ continue → vuelve al while
        │   └─ return → sale de todo
        └─ except
            └─ mensaje de error → vuelve al while
    Parámetros:
    ms_parausuario(Str): mensaje a editar acerca de información del numero que se proporcinará en el input. 
    esvalido_cero(boolean): True por defecto si no se proporciona un valor. 
    
    Retorna:
    numero(float)
    '''
    while True:
        try:
            entrada=input(ms_parausuario)
            if entrada == "":
                raise TypeError("# test 8.2:Ejecución cancelada por el usuario")
            numero=float(entrada)
            if not esvalido_cero and  numero==0: 
                #Para valores booleanos, usa if not variable en lugar de comparar con False.if esvalido_cero==False and  numero==0: 
                print('# test 8.2:el número no puede ser cero, introduce un valor válido')
                continue
            return numero
        except ValueError:
            print('#8.2 test : el número  debe ser entero o decimal')

# 8.2  test
#while True:
try:
    numerador=input_numero('#8.2 test  :ingresa un numero entero o decimal como dividendo :',)
    print('#8.2 test  :el dividendo es :',numerador)
    denominador=input_numero('# test 8.2:ingresa un numero entero o decimal como divisor diferente a cero: ',False)
    print('#8.2 test :el dividendo es :',denominador)
    print('#8.2  test:La división entre:',numerador,'/',denominador,' es:',round(numerador/denominador,3))
    #break
except TypeError:
    print('#8.2 test: TypeError:Operacion Cancelada por usuario,\n vuelve a intentarlo proporcionando números validos')
    #break

# ==================================================
# Kata  - 
# **Enunciado: 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista
#excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre",
#Serpiente Pitón, "Cocodrilo", "Oso"].Usa la función filter()
#  
# ==================================================

#9 Función que incorpora Filter para obtener lista  donde se excluyen los elementos que se encuentran en otra.

def validacion_mascotas(animals:list,list_excluded=['Mapache','Tigre','Serpiente Pitón','Cocodrilo','Oso']):
 #parámetros sin valor , antes de los que tienen valor por defecto.
    '''
    Función que permite filtrar una lista para excluir elementos mencionados en otra lista que se proporciona

    Parámetros:
    animals(list): lista completa de elementos a evaluar.
    list_excluded(list): lista de elemntos a excluir.
    Retorna:
    list
    '''    
    list_animallower=[]
    list_excludedlower=[]
    for animal in animals:
        list_animallower.append(animal.lower())
    for excluded in list_excluded:
        list_excludedlower.append(excluded.lower())

    return list(filter(lambda x:x not in list_excludedlower,list_animallower))

# 9 test 
print('#9 test:',validacion_mascotas(['gato','colibrí','serpiente','cocodrilo','perro']))


# ==================================================
# Kata  - 
# **Enunciado: 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una
# excepción personalizada y maneja el error adecuadamente. 
# ==================================================

#10 Funcion lista numero y promedio como manejo errores.
class ErrorParamatroVacio(Exception):
        '''
        Clase de exception personalizada para errores de lista vacia'''
        def __init__(self,mensaje='La lista no puede estar vacia'):
            super().__init__(mensaje)
    
def promedio_lista(numeros:list):
    '''
    Funcion que calcula el promedio de un lista
    
    Parámetros:
    numeros (list): lista de números (int o float)
    
    Retorna:
    float: promedio de los números
    
    Lanza:
        ErrorParametroVacio: si la lista está vacía
        TypeError: si algún elemento no es numérico
    '''
    if not numeros:
        raise ErrorParamatroVacio('Error, la lista está vacia')
    
    try:
        promediokata=sum(float(n) for n in numeros)/len(numeros)
        return promediokata
    
    except (ValueError,TypeError):
        raise Exception('Error,elementos en lista inválidos,ingresa una lista de números y vuelve a intentarlo.')
            #nota, si deseo incluir respuesta la método sin error y solo mensaje informativo,  uso este codigo:
            # reemplazo lineas de:
            #raise -> por: print(texto)
            #ej: print('Error,elementos en lista inválidos,ingresa una lista de números y vuelve a intentarlo.')

    
#10 test : 3 ejemplos con 1 valido y dos con error y el manejo de la excepcion 
listallena=[4,67,4,2,78] #para test 10.1
listavacia=[] #para test 10.2
listatextos=[5,'jc','rt',4,7] #para test 10.3

#10 test10.1 se incluye un exception para continuar con ejecución de código, informando el error únicamente.
try: print('#10 test 1: para la lista:',listallena,' el promedio es:' ,promedio_lista(listallena))
except Exception as e:
    print(e)

#10 test10.2 se incluye un exception para ontinuar con ejecución de código, informando el error únicamente.
try: print('#10 test 2: para la lista:',listavacia,' el promedio es:' ,promedio_lista(listavacia))
except Exception as e:
    print('#10 test 2:',e)
#10 test10.3 se incluye un exception para ontinuar con ejecución de código, informando el error únicamente.
try: print('#10 test 3: para la lista:',listatextos,' el promedio es:' ,promedio_lista(listatextos))
except Exception as e:
    print('#10 test 3:',e)



# ==================================================
# Kata  - 
# **Enunciado: 11.  Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un
# valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja 
# las excepcionesadecuadamente.
# ==================================================

#11 validación de edad proporcionada por usuario en un input y manejo de errores. Uso while, try, except.

def validacion_edad(min=0,max=120):
    '''
    Función que solicta al usuario su edad, validando que se encuentre dentro del rango que se defina. 
    Por defecto, el rango es min 0 max 120

    Parámetros:
    min(float): edad mínima aceptable
    max(float): edad mñáxima aceptable
    
    Retorna:
    float: edad proporcionada por el usuario.
     
     '''
    while True:
        try:
            edad=input('# test 11: ingresa tu edad en años:')
            if edad== "":
                raise TypeError("# test 11: Ejecución cancelada por el usuario o ingresa edad en números")
            else:
                edadnumero=float(edad)
                if edadnumero<min or edadnumero>max:
                    print('el número no está en el rango válido:',min,'-',max,'vuelve a intentarlo')
                    continue
                print(f'La edad indicada es:{edadnumero}')
                return edadnumero

        except (TypeError,ValueError):
             print('# 11 test:vuelve a intentarlo,proporcionando un valor válido')
#11  test 
print('#11 test:')
validacion_edad()


# ==================================================
# Kata  - 
# **Enunciado: 12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra.
#  Usa la función map().
# ==================================================

#12 Uso de funciones y metodos de string: split., map y lambdas

def frase_longitudpalabra(frase:str):
    '''
    Crea una lista con la longitud de las palabras de la frase proporcionada.
    
    Parámetros

    Parámetros:
    frase(str): frase a evaluar y usada para crear  lista de longitudes.
    
    Retorna:
    list
    '''
    longitudes=[]
    return list(map(lambda x:len(x),frase.split()))

#12 test 
frase='Hola esta es mi frase'
print('# 12 test:Las palabras de esta frase:','"',frase,'"',',tienen esta longitud:',frase_longitudpalabra(frase))

# ==================================================
# Kata  - 
# **Enunciado: 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en
# mayúsculas y minúsculas. Las letras no pueden estar repetidas .Usa la función map()
# ==================================================

#13 String en un listado de tuplas con cada letra en mayúscula y minúscula. Uso de replace y set para generar string únicos. 

def lista_unicos(conjunto_caracteres):
    '''
    funcion que obtiene caracteres únicos de un string y devuelve listado de estos en mayúscula y minúscula
    
    Parámetros:
    conjunto_caracteres(str): string o frase
    
    Retorna:
    list: listado de tuplas
    '''
    letras_unicas=set(conjunto_caracteres.replace(' ','')) #generar un string sin espacios y unicos
    return list(map(lambda x:(x.upper(),x.lower()),letras_unicas))

#13 test 

string_test='este es un ejemplo'
print('#13 test',lista_unicos(string_test))

# ==================================================
# Kata  - 
# **Enunciado: 14. Crea una función que retorne las palabras de una lista de palabras que comience con
# una letra en especifico. Usa la función filter().
# ==================================================

#14 Uso de filter y función dentro de esta que evalua la condición 

def palabra_validada(palabra:str,letra:str):
    '''
    Parámetros:
    palabra(str): palabra a evaluar, debe ser string. En caso ser número, la función convierte el mismo a string. 
    letra(str): letra con la que evaluar la palabra
    Retorna:
    bool: true si la palabra empieza con la letra seleccionada, False de lo contrario
    '''
    if (str(palabra)[0]).lower()==letra.lower():
        return True
    else:
        return False
    
def lista_palabrasconletra(lista:list,letra):
    '''
    Parámetros:
    lista(list):listado de palabras, no admite números.
    letra(str): letra con la que evaluar la palabra
    Retorna:
    list: listado con todas las palabras que empiezan con la letra seleccionada.
    '''
    return list(filter(lambda x:palabra_validada(x,letra),lista))

#14 test de Filter que incluye otra función. 
lista_filter=['Mateo','Miguel','marco','Indiara','juan',56]
print('#14 test')
print('La lista es:',lista_filter)
print(lista_palabrasconletra(lista_filter,'m'),'comienza con m')
print(lista_palabrasconletra(lista_filter,'i'),'comienza con i')
print(lista_palabrasconletra(lista_filter,'5'),'comienza con 5')#en caso exista alguna motivo para que la lista de palabras pudiese contener números.


# ==================================================
# Kata  - 
# **Enunciado: 15. Crea una función lambda que sume 3 a cada número de una lista dada.
# ==================================================

#15 lambda para sumar un numero a los brindados en una lista. 

#15 test
number_list=[5,7,3,7,]
funcion_lambda=list(map(lambda x:x+3,number_list))
print('#15 test:','la lista original es',number_list,',+3 , tenemos',funcion_lambda)


# ==================================================
# Kata  - 
# **Enunciado: 16. Escribe una función que tome una cadena de texto y un número entero n 
# como parámetros y devuelva una lista de todas las palabras que sean más largas que n.
# Usa la función filter()
# ==================================================

#16  Uso función con  filter para evaluar longitud de palabras en cadena de texto. Uso de lambda, y split para dividir cadena de texto.

def valida_longitud(frase:str,n:int):
    '''
    Parámetros:
    frase(str): cadena de texto a evaluar.
    longitud(int): numero entero a usar para validar longitud de palabras
    Retorna
    list: listado con todas las palabras que empiezan con la letra seleccionada.
    '''
    return list(filter(lambda x: len(x)>n,frase.split()))

#16 test 
cadena_texto='hola tú y tu tío como está'
print('#16 test:',valida_longitud(cadena_texto,2))


# ==================================================
# Kata  - 
# **Enunciado: 17. Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos setenta y 
# dos (572). Usa la función reduce()
# ==================================================

#17 Funcion usando reduce para devolver único numero a partir de lista de dígitos. 

def numero_completo(list_digitos:list):
    '''
    Función que toma listado de digitos y agrupa todos en un número único
    Parámetros:
    list_digitos(list): listado de digitos
    Return:
    int: número creado a partir de union de dígitos'''
    
    return int(reduce(lambda x,y:str(x)+str(y),list_digitos))

#opción 2, si se restringe a valores del 0 al 9 en el listado
def numero_completoii(list_digitos: list) -> int:
    return reduce(lambda x, y: x * 10 + y, list_digitos)

#17 test 
print('#17 test:',numero_completo([3,5,8,9,1,34]))
print('#17 test ii:',numero_completoii([3,5,8,9,1,3]))#falla si en la lista hay mas de dígito

# ==================================================
# Kata  - 
# **Enunciado: 18.Escribe un programa en Python que cree una lista de diccionarios que contenga
# información de estudiantes (nombre, edad, calificación) y use la función filter para extraer
# a los estudiantes con una calificación mayor o igual a 90. Usa la función filter()
# ==================================================

#18 Programa para registrar y filtrar en base a  calificación de estudiantes con filter. 

estudiantes=[] #lista para almacenar los estudiantes.

#18 parte I: registro
def registrar_estudiantes():
    '''
    Registro de:  nombre, edad, calificación de un estudiante en una lista de diccionarios
    Retorna:
    list: lista de dicionarios con los alumnos registrados '''
    total_estudiantes=int(input('#18 indica el total de estudiantes a registrar:'))

    for indice in range(total_estudiantes):
        nombre=input(f'Nombre del estudiante {indice+1}: ')
        edad = int(input(f'Edad del estudiante {indice+1}: '))
        calificacion=int(input(f'calificacion del estudiante {indice+1}:'))
        estudiantes.append({'nombre':nombre,'edad':edad, 'calificacion':calificacion})

    return estudiantes

#18 parte II: filtro considerando todos los datos

def alumnos_sobresalientes(nota=90):
    '''
    Función que filtra un listado de diccionarios vinculados a la función 
    registrar_estudiantes()
    Parámetros:
    nota(int): nota de 90 por defecto para filtrar a sobresalientes.
    Retorna(list):listado de diccionarios con todas sus claves.
    '''
    return list(filter(lambda x:x['calificacion']>=90,estudiantes))

#18 parte IIii: filtro considerando solo 2 claves 'nombre' y 'calificacion'

def alumnos_sobresalientesii(nota=90):
    '''
    Función que filtra un listado de diccionarios vinculados a la función 
    registrar_estudiantes()
    Parámetros:
    nota(int): nota de 90 por defecto para filtrar a sobresalientes.
    Retorna(list):listado de diccionarios con dos claves 'nombre' y 'calificación'
    '''
    sobresalientesii=(list(filter(lambda x:x['calificacion']>=90,estudiantes)))
    return [{'nombre':sobresalienteii['nombre'],'calificacion':sobresalienteii['calificacion']}
    for sobresalienteii in sobresalientesii]

#18 test
registrar_estudiantes()
print('#18 creada la lista de diccionarios:',estudiantes)
print('#18 alumnos sobresalientes:',alumnos_sobresalientes())
print('#18 alumnos sobresalientesii:',alumnos_sobresalientesii())

# ==================================================
# Kata  - 
# 19. Crea una función lambda que filtre los números impares de una lista dada.
# ==================================================

#19 Funciones , filter para filtrar numeros impares en lista.

def impares_lista(lista:list):
    return list(filter(lambda x:x%2==0,lista))

#19 test
numeros=[4,6,9,10,13,17,1,8]
print('#19 test',impares_lista(numeros))


# ==================================================
# Kata  - 
# 20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. 
# Usa la función filter()
# ==================================================

#20 uso de lista y filter segun tipo de dato. 

lista_elementos=[4,3.5,'hola','34',6,'pepito']
print('#20 test:para lista:',lista_elementos,'los tipo:int son:')
print(list(filter(lambda x:type(x)==int,lista_elementos)))

# ==================================================
# Kata  - 
# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda
# ==================================================

#21 Operador potencia** y lambda.

cubo=lambda x: x*x*x

#21 test
print('#21 test',cubo(4.2))

# ==================================================
# Kata  - 
# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.Usa la función reduce() .
# ==================================================

#22 Uso de reduce para tener producto de valores.

from functools import reduce

def producto_total(lista_numerica:list):
    '''
    Funcion que calcula el producto total de una lista de numeros.
    Parámetros:
    lista_numerica(list): lista de números.
    Return:
    float: producto de los números.
    '''
    return reduce(lambda x,y:x*y,lista_numerica)

#22 test
lista_numerica=[2,4,5,8,10.4,6]
print('#test22:',producto_total(lista_numerica))

# ==================================================
# Kata  - 
# 23. Concatena una lista de palabras.Usa la función reduce() .
# ==================================================
#23 Uso de reduce y lista.

lista_palabras=['muchas','palabras','en','una','frase','con','reduce']

print('#23 test:',str(reduce(lambda x,y:x+' '+y,lista_palabras)))

# ==================================================
# Kata  - 
# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce() .
# ==================================================

#24 Uso de reduce para valores

lista_valores=[4,6,20,55,25,56,2,3]

print('#23 test:',float(reduce(lambda x,y:x-y,lista_valores)))

# ==================================================
# Kata  - 
# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
# ==================================================
#25 len de cadena texto

def longitud_cadena(frase:str):
    '''
    función que cuenta el nñumero de caracteres en una cadena de texto
    Parámetros:
    frase(str): cadena de texto
    Return:
    int: número integer con la longitud de una frase. 
    '''
    return len(frase)

#25 test
frase='tengo esta frase'
print('#test 25:la longitud de esta frase:"',frase,'"es :',longitud_cadena(frase))

# ==================================================
# Kata  - 
# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.
# ==================================================

#26 Funcion lambda para calculo de resto, uso operador '%'.

resto=lambda x,y: x%y
#26 test
x=5
y=2
print('el resto de:',x,'/',y,' es:',resto(x,y))

# ==================================================
# Kata  - 
# 27. Crea una función que calcule el promedio de una lista de números.
# ==================================================
#27 Promedio de lista numeros. Uso de Map y funciones. 

def promedio_lista(lista:list):
    '''
    Función que calcula el promedio de una lista de números
    Parámetros:
    lista(list): lista de números
    Return:
    float: promedio
    '''
    suma=reduce(lambda x,y:x+y,lista)
    return suma/len(lista)

# ==================================================
# Kata  - 
# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
# ==================================================

#28.1 Opcion 1:Funcion, uso de diccionario para conteo, concepto de no hashable y bucle. 
def elemento_duplicadoi(lista:list):
    '''
    Funcion que evalua los elementos de una lista
     Inicio función
   └─ Crear dic_conteo
   └─ For cada item:
       ├─ Si contador 0 → incrementar → siguiente iteración
       └─ Si contador !=0 → return item → función termina
   └─ Fin del for → return None  si no hay repetidos'''

    dic_conteo= {str(elemento): 0 for elemento in lista}
    for item in lista:
        buscar=str(item)
        if dic_conteo.get(buscar)==0:
            dic_conteo[buscar]+=1
        else:
            print(f"Elemento duplicado encontrado: {item}")
            return item
    return None #si no hay duplicados

#28.1 test Opcion 1:
print('#28.1 test Opcion 1:')
print(elemento_duplicadoi(['pepe',['fido','juan'],5,4,6,1,['fido','juan']]))

#28.2 Opcion 2: set , bucle for.

def elemento_duplicadoii(lista:list):
    aparece_lista=set()
    for elemento in lista:
        if str(elemento) in aparece_lista:
            return
            print('Opc2:Elemento duplicado encontrado:',elemento)
            elemento
        else :
            aparece_lista.add(str(elemento))
    return None

#28.2 test Opcion2:
print('#28.2 test Opcion 2:')
print(elemento_duplicadoi(['pepe',['fido','juan'],5,4,6,1,['fido','juan']]))


# ==================================================
# Kata  - 
# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los 
# caracteres con el carácter '#', excepto los últimos cuatro.
# ==================================================

#29 Funciones, indexación y método string replace.

def cadena_incognito(frase: str):
    if len(frase) <= 4:
        return frase
    return "#" * (len(frase) - 4) + frase[-4:]

#29 test 

frase='hola como estas'
print('#29 test: ',cadena_incognito(frase))


# ==================================================
# Kata  - 
# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas 
# por las mismas letras pero en diferente orden.
# ==================================================

#30 funcion uso indexacion para invertir string.

def confirmar_anagrama(palabra_a,palabra_b):
    '''
    Función que devuelve true o false al validar que dos palabras son anagramas
    Parámetros:
    palabra_a(str): palabra 1 
    palabra_b(str): palabra 2
    Return: 
    boolean: true or false
    '''
    
    if palabra_a.lower()==palabra_b[::-1].lower():
        return True
    else: return False

#30 test 
palabra_a='Roma'
palabra_b='Amor'
palabra_c='Amore'
print('#30 test:son anagramas?',confirmar_anagrama(palabra_a,palabra_b),'para las palabras:',palabra_a,' ',palabra_b)
print('#30 test:son anagramas?',confirmar_anagrama(palabra_a,palabra_c),'para las palabras:',palabra_a,' ',palabra_c)

# ==================================================
# Kata  - 
# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un
# nombre para buscar en esa lista. Si el nombre está en la lista, se imprime un mensaje indicando
# que fue encontrado, de lo contrario, se lanza una excepción.
# ==================================================

#31.2 Uso de métodos de string strip, lower.Manejo de excepciones. List comprehension
def lista_nombresii(ms_parausuario='Proporciona nombres para listado.\nSi se ingresan varios utilizar "," '
'para separarlos. Press Enter al terminar: '):
    '''
    Función que solicita mediante input, nombres para un listado y luego un nombre a validar si 
    está o no en la lista.
    Los nombres se pueden proporcionar de manera individual o varios separados por comas.
    cuando se termina de proporcionar nombres, el usuario debe introducir Enter para pasar al 
    segundo proceso.
    Return:
    lista_nombre(list): lista con nombres proporcionados.     
    '''
    #parte: inputs de nombres 
    lista_nombre = []
    entrada =input(ms_parausuario).strip().lower()
    nombres_limpios=[]
    while entrada: #equivalente a entrada!=''
        nombres_input=[nombre.strip()for nombre in entrada.split(',') if nombre.strip()!='']
        # nombre.split()!='' podria quedarse en nombre.split()
        for name in nombres_input:
            if name not in lista_nombre:
                lista_nombre.append(name)
            else:
                print(f'Este nombre:"{name}" ya está en la lista')
        entrada =input(ms_parausuario).strip().lower()
    
    #parte II: Validación con Manejo de Excepciones.
    nombre_validar =input('\n¿Qué nombre deseas buscar?: ').strip().lower()

    try:
        if nombre_validar in lista_nombre:
            print(f'✓Búsqueda Existosa:"{nombre_validar}" fue encontrado.')
        else:
            # Lanzamos la excepción si no existe
            raise ValueError(f"El nombre '{nombre_validar}' no existe en la lista.")
            
    except ValueError as e:
        # Aquí capturamos el error y mostramos el mensaje amigablemente
        print(f"Aviso del sistema: {e}")
    
    return lista_nombre

#31.2 test 
print('#31.2 test:')
lista_nombresii()


# ==================================================
# Kata  - 
# 32. Crea una función que tome un nombre completo y una lista de empleados, busque
# el nombre completo en la lista y devuelve el puesto del empleado si está en la lista,
# de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
# ==================================================

#32 Creacion de una función que normaliza string para optimizar busqueda

#32 EXTRA :Creacion función normalizar datos fuera de clase Empleados

import unicodedata

def normalizar_para_busqueda(texto):
    # 1. Convertimos a minúsculas y quitamos espacios
    texto = texto.lower().strip()
    
    # 2. Protegemos la ñ temporalmente con un símbolo único
    texto = texto.replace('ñ', '##n##')
    
    # 3. Normalizamos tildes y diéresis (á -> a, ü -> u)
    texto = unicodedata.normalize('NFKD', texto)
    texto = ''.join([c for c in texto if not unicodedata.combining(c)])
    #ejemplo import unicodedata
    '''
    texto = "GuáâU"
    destildado = unicodedata.normalize('NFD', texto)
    resultado = "".join(c for c in destildado if unicodedata.combining(c) == 0)

    print(resultado) # Salida: GuaaU
    '''
    
    # 4. Recuperamos la ñ
    texto = texto.replace('##n##', 'ñ')

    return texto

#32 Parte I: creacion de lista para guardar a empleados
 
# 1. Creo un Contenedor para todos los objetos de esta clase que voy a crear (Fuera de la clase).

mis_empleados = []

print(mis_empleados)

#32 Parte II: creacion de clase empleado para crear un 'molde' para crearlos y métodos.  

# 2. defino la clase y sus métodos.

class Empleado:
    """
    Clase referencia a empleado en la empresa
    """
    def __init__(self, nombre,puesto,**datos_adicionales):
        """
        Constructor de la clase Empleado.
        Args:
            nombre (str): El nombre del empleado.
            puesto (str): La posición del empleado.
            normalizado(str): nombre en lower y sin caracteres especiales. 
        """
        # Creamos atributos y asignamos el valor de los parámetros del método constructor
        self.nombre= nombre
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
        self.puesto = puesto
        if datos_adicionales:
            print(f"DEBUG: Se recibieron datos adicionales que ignoramos: {datos_adicionales.keys()}")
        self.normalizado = normalizar_para_busqueda(nombre)
    
    # Este método permite que al hacer print( del objeto):
    def __str__(self):
        return f"Nombre: {self.nombre} | Puesto: {self.puesto}"

    
    def validar_empleado(self,texto_a_buscar:str,exacto=True):
        '''
        Funcion que valida un nombre de un empleado con nombre proporcionado, el cual por defecto
        debe ser igual, pero  se puede validar si es 'contenido' en los parámetros, cambiando exacto=False.
        Devuelve el puesto del empleado o el texto 'no trabaja aquí'.

        Parámetros
            texto_a_buscar(str):nombre del empleado
            exacto(bool):True si es busqueda exacta, por defecto.False si solo esta contenido.
      
        Return
            tuple(self.nombre:self.puesto)
            str: print(texto_a_buscar:'no trabaja aquí'.)
        '''
        valor_limpio=normalizar_para_busqueda(texto_a_buscar)
        if exacto==True:
            if self.normalizado==valor_limpio:
                return True
            else: return False
            
        if exacto==False:
            if valor_limpio in self.normalizado:
                return True
            else: return False
#32 Parte III : Creacion de datos para cargar

#EXTRA : parte IIIi - crear empleados de manera aleatoria

# Listas base con nombres europeos y puestos
nombres_base = ['Hans Müller', 'Stefan Schröder', 'Lukas Weber', 'Klaus Köhler', 'Emma Béranger', 
    'Chloe Masson', 'Florence Dubois', 'Luca Rossi', 'Oliver Smith', 'Matteo Ricci', 
    'Sven Lundqvist', 'Lars Öberg', 'Astrid Björk', 'Bjorn Ibáñez', 'Freya Jørgensen', 
    'Alessandro Volpi', 'Giulia Ferré', 'Enzo Beltrán', 'Bastien Gauthier', 'Amélie Poulain', 
    'Müller Espósito', 'Schneider Alarcón', 'Pietro Guglielmi', 'Sasha Ivánov', 
    'Dimitri Kuznetsóv', 'Ivan Petróv', 'Ingrid Sjöberg', 'Anders Ångström', 
    'Margot Crête', 'Antoine Legrand']

puestos_base = [
    "Analista de Datos", "Desarrollador Python", "Gerente de Proyecto", 
    "Especialista en QA", "Diseñador UI/UX", "Arquitecto de Software",
    "Administrador de Sistemas", "Consultor IT"
]

#32 Parte III : Creacion de datos para cargar

# EXTRA : parte IIIii crear los datos a cargar incluyendo campo normalizado

import copy
import random

# Lista donde guardaremos los diccionarios
datos_empleadosii =[]
copia_nombres_base=copy.deepcopy(nombres_base)
copia_puestos_base=copy.deepcopy(puestos_base)
random.shuffle(copia_nombres_base)
random.shuffle(copia_puestos_base)

print(copia_nombres_base)
print(copia_puestos_base)

# Generación de 30  diccionarios en una lista
for _ in range(len(copia_nombres_base)):
    #se usa _ porque solo importa repetir, no el valor dentro de range
    registro = {
        'nombre':copia_nombres_base.pop(0),
        'puesto':random.choice(puestos_base)
        }
    registro.update({'normalizado':normalizar_para_busqueda(registro['nombre'])})
    
    datos_empleadosii.append(registro)

#32  Carga de datos a objeto 

# 3.Creo los objetos de manera manual o masiva almacenándolos en el contenedor. 
#   nota:Info y data en 33 Parte III : creacion de datos y almacenados en 'datos_empleadosii'

carga_empleados_i=[Empleado(**claves) for claves in datos_empleadosii]
mis_empleados.extend(carga_empleados_i)

#33 Test: buscar empleados que coincidan con un texto proporcionado
def emp_validados(texto,igual=True):
    texto_n=normalizar_para_busqueda(texto)
    validados=[]
    if igual==True:
        for empleado in mis_empleados:
            add=empleado.validar_empleado(texto_n,igual)
            if add==True:
                validados.append(empleado)
        if not validados:
                print(f'"{texto}" no trabaja aquí.')
        else:
            print(f'Con nombre de empleado :"{texto}":')
            print([{"nombre": obj.nombre, "puesto": obj.puesto} for obj in validados])
        
    if igual==False:
        for empleado in mis_empleados:
            add=empleado.validar_empleado(texto_n,igual)
            if add==True:
                validados.append(empleado)
        if not validados:
            if validados:
                print(f'No hay empleados con coincidencias parciales con {texto}.')
        else:
            print(f'Con:"{texto}",hay estas conincidencias:')
            print(*[{"nombre": obj.nombre, "puesto": obj.puesto} for obj in validados],sep="\n")
            # para separarlos por linea puedo agregar * antes del [ y despues del ] ,sep="\n"


#32 Test 
print('#32 test')
nombre_buscar_valido=mis_empleados[2].nombre
emp_validados('amelie oulain',True)
emp_validados(nombre_buscar_valido,True)

# ==================================================
# Kata  - 
#33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
# ==================================================

#33 funcion lambda suma de elementos  dos lista

suma_listas=lambda x,y: sum(x)+sum(y)

#33 test 
x=[3,5,6,7,2]
y=[4,5,66,7]
print('#33 test:la suma de las 2 listas es',suma_listas(x,y))

# ==================================================
# Kata  - 
# 34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son:
# crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos métodos para manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las mismas.

# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.

# ==================================================
#34 Creacion de Clase Arbol y sus métodos para crear tronco, ramas. Uso de Clases,funciones lambdas.

class Arbol:

    '''Clase refencia a un arbol'''

    def __init__(self,nombre,ramas=[],tronco=1):
        '''
        Constructor de la clase Árbol.
        Inicializa un árbol con un tronco de longitud 1 y una lista vacía de ramas.
        Args:
                Nombre(str): es la especie de árbol o nombre asignado
                tronco (int):longitud de tronco
                ramas (list):cada elemento representa longitud de la rama
        '''
        self.nombre=nombre
        self.ramas=ramas
        self.tronco=tronco # es la longitud del tronco que siempre es 1 al iniciar.

    def __repr__(self):
        return f'''<El {self.__class__.__name__}:{self.nombre}
longitud tronco:{self.tronco}
total ramas:{len(self.ramas)}
longitud de ramas:{self.ramas}>'''

    def crecer_tronco(self):
        '''método crecer_tronco para aumentar la longitud del tronco en una unidad.'''
        self.tronco+=1
        return self.tronco
    
    def nueva_rama(self):
        '''
        método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.'''
        self.ramas.append(1)
        return self.ramas
    
    def crecer_ramas(self):
        '''método crecer_ramas para aumentar en una unidad la longitud de todas las ramas'''
        self.ramas=[x+1 for x in self.ramas]
        return self.ramas

    def quitar_rama(self,posicion_rama:(int)):
        '''método quitar_rama para eliminar una rama en una posición específica.
        posición_rama(int):segun posición en lista, primera posición es 0, etc'''
        if posicion_rama<=(len(self.ramas)-1):
            print('Se ha borrado la rama',(posicion_rama+1),'ºposición:',self.ramas.pop(posicion_rama))
            return self.ramas
        else:
            print('No existe rama en esa posición. las ramas son:',self.ramas)

    def info_arbol(self):
        '''método info_arbol para devolver información sobre la longitud del tronco,
          el número de ramas y las longitudes de las mismas.'''
        return f'El {self.__class__.__name__}:{self.nombre}\n esta compuesto por:\n\
        -un tronco de longitud :{self.tronco}\n\
        -total de ramas:{len(self.ramas)},con estas longitudes:\n\
        {[f'{x}' for x in self.ramas]}'
 
#34 Test 1
Olivo=Arbol('Olivo1')
print('#34 Test :1.Crear un árbol.Validacion de creacion del arbol')
print(repr(Olivo))

#34 Test 2
Olivo.crecer_tronco()
print('#34 Test :2.Hacer crecer el tronco del árbol una unidad.Validacion de crecer_tronco')
print(repr(Olivo))

#34 Test 3 Añadir una nueva rama al árbol.
Olivo.nueva_rama()
print('#34 Test :3.Añadir una nueva rama al árbol.Validacion de nueva_rama')
print(repr(Olivo))

#34 Test 4
Olivo.crecer_ramas()
print('#34 Test :4.validacion de crecer_rama')
print(repr(Olivo))

#34 Test 5 Añadir dos nuevas ramas al árbol.
for _ in range(2):
    Olivo.nueva_rama()# para que hayan nuevas ramas y quitar alguna luego
print('#34 Test 5:Añadir dos nuevas ramas al árbol.')
print(repr(Olivo))

#34 Test 6 Retirar la rama situada en la posición 2.
print('#34 Test 6.retirar la rama en posición 2 (def quitar_rama)')
Olivo.quitar_rama(1)
print(repr(Olivo))

#34 Test 7 Obtener información sobre el árbol.
print('#34 Test 7. Obtener información sobre el árbol.')
print(Olivo.info_arbol())

# ==================================================
# Kata  - 
# 36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta
# corriente. Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y
# agregar dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False .
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no
# poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual.
# Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
# PROYECTO LÓGICA: Katas de Python 3
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
# ==================================================

#36 Creacion de clase y métodos propios. 

class UsuarioBanco:
    '''
    Clase representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta
    corriente.
    '''
    def __init__(self,nombre:str,saldo:float,tiene_cuenta:bool=False):
        '''
        Método constructor.
        Args:
            nombre(str):nombre y apellido del usuario
            saldo(float):dinero disponible en cuenta
            tiene_cuenta(bool): si tiene o no cuenta.False por defecto.
        '''
        self.nombre=nombre
        self.saldo=saldo
        self.tiene_cuenta=tiene_cuenta

    def retirar_dinero(self,importe_retirar):
        if self.tiene_cuenta==True and self.saldo>=importe_retirar:
            self.saldo-=importe_retirar
        
    def transferir_dinero(self,cuenta_destino,importe_transferencia):
        '''
        Método constructor.
        Args:
            cuenta_destino():nombre de cuenta destino de la transferencia. 
            importe_transferencia(): importe a transferir 
        '''
        try:
            #if not hasattr(cuenta_destino,'saldo'): (reemplazado por except)
            #¿Este objeto tiene este atributo o método?
            #    return "Error: La cuenta destino no es un objeto de usuario válido."
            if self.saldo>=importe_transferencia and cuenta_destino.nombre:
                self.saldo-=importe_transferencia
                cuenta_destino.saldo+=importe_transferencia
                return f'Tranferencia efectuada por:{importe_transferencia}'
            else: return f'No efectuada: Saldo insufuciente o cuenta_destino inexistente'
        except AttributeError:
            # Si cuenta_destino no tiene .saldo o .nombre, caerá aquí
            return 'Error:La cuenta destino no es válida o no existe'
        
    def agregar_dinero(self,importe_agregar):
        if self.tiene_cuenta==True:
            self.saldo+=importe_agregar
            return f'Saldo incrementado en {importe_agregar}'
        else: return f'Este usuario:{self.nombre} no tiene cuenta'
    
    def __repr__(self):
        # Usamos !r en los f-strings para que los strings aparezcan con comillas
        return f"UsuarioBanco(nombre={self.nombre!r}, saldo={self.saldo}, tiene_cuenta={self.tiene_cuenta})"
        
#36 Test 1:

#1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con
#saldo inicial de 50, ambos con cuenta corriente.

alicia=UsuarioBanco('Alicia',100,True)
bob=UsuarioBanco('Bob',50,True)

#36 Test 2. Agregar 20 unidades de saldo de "Bob".
bob.agregar_dinero(20)

bob.saldo

#36 Test 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
bob.transferir_dinero(alicia,80)
print('#36 Test 3 bob saldo',bob.saldo)
print('#36 Test 3 alicia saldo',alicia.saldo)

##36 Test 4. Retirar 50 unidades de saldo a "Alicia".
alicia.retirar_dinero(50)
print('#36 Test 3 alicia saldo',alicia.saldo)

#36 Test  estado final de los objetos creados

print(bob.__repr__())
print(alicia.__repr__())

# ==================================================
# Kata  -
# 37. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: contar_palabras ,
# reemplazar_palabras , eliminar_palabra . Estas opciones son otras funciones que tenemos que definir primero y llamar dentro
# de la función procesar_texto .
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto por una palabra_nueva . Tiene que devolver el texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra
# eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar", "eliminar") y un
# número de argumentos variable según la opción indicada.
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto
# 
# ==================================================

#37 Uso de clase para grupar funciones. Métodos de strings.

class text_processor:
    '''conjunto de métodos para procesar textos'''

# 1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra 
#   en el texto. Tiene que devolver un diccionario.   
    @staticmethod
    def contar_palabras(string:str):
        '''
        Función que cuenta las veces que aparece una palabra en el texto
        Parámetros:
            string(str): texto a evaluar
        Retorna:
            dic: diccionario de clave=palabra: valor=veces
 
           '''
        palabras=(string.lower().replace(',','')).split()
        #Opc 1: list comprenhension, más lento.
        #unicos=list(set(palabras))
        #return {unico:palabras.count(unico) for unico in unicos}

        dic_conteo = {}
        for palabra in palabras:
        # Si p existe, suma 1; si no, empieza en 0 y suma 1
            dic_conteo[palabra] = dic_conteo.get(palabra,0) + 1
        return dic_conteo

#2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto
#   por una palabra_nueva . Tiene que devolver el texto con el remplazo de palabras.
    @staticmethod
    def remplazar_palabras(string:str,palabra_original:str,palabra_nueva:str):
        '''
        remplaza una palabra_original del texto por una palabra_nueva .
        Tiene que devolver el texto con el remplazo de palabras
        '''
        #este tendria un error si hubiese punto o si la frase empezase con la palabra
        #remplazada=string.replace(f' {palabra_original} ',f' {palabra_nueva} ')
        #return remplazada

        string_dividido=string.split()
        texto_en_palabras=[palabra_nueva if palabra_original.lower()==palabra.lower() 
                           else palabra for palabra in string_dividido]
        string_unido=' '.join(texto_en_palabras)
        return string_unido
#3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver 
#   el texto con la palabra eliminada.
    @staticmethod
    def eliminar_palabras(string:str,palabra_eliminar:str):
        '''
        eliminar_palabra para eliminar una palabra del texto. Y devuelve el texto
        con la palabra eliminada
        '''

        string_dividido=string.split()
        texto_en_palabras=[''if palabra.lower()==palabra_eliminar.lower() 
                           else palabra for palabra in string_dividido]
        string_unido=' '.join(texto_en_palabras)
        return string_unido
    
#4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar",
#  "eliminar") y un número de argumentos variable según la opción indicada.Caso de uso:
#   Comprueba el funcionamiento completo de la función procesar_texto
    @staticmethod
    def procesar_texto(string:str, opcion: str, *args):
        '''
        Ejecuta operaciones de procesamiento sobre un texto dado.

            Args:
                texto (str): El texto base a procesar.
                opcion (str): Acción a realizar ('contar', 'reemplazar', 'eliminar').
                *args: Argumentos variables según la opción:
                    - 'contar': No requiere argumentos adicionales.
                    - 'reemplazar': Requiere (palabra_original, palabra_nueva).
                    - 'eliminar': Requiere (palabra_a_eliminar,).

            Returns:
                Dependiendo de la opción, devuelve un dict (conteo) o un str (texto modificado).
        '''
        if opcion == 'contar':
            return text_processor.contar_palabras(string)
        
        elif opcion == 'remplazar':
            # args debe incluir (palabra_original, palabra_nueva)
            return text_processor.remplazar_palabras(string, *args)
        
        elif opcion == 'eliminar':
            # args debería ser (palabra_a_eliminar,)
            return text_processor.eliminar_palabras(string, *args)
        
        else:
            return 'Opción no válida'
#37 Test
print('#37 Test de funciones individuales ')

texto='Esto es una prueba de string, esto es una prueba de texto, si se repite'

print('#37 Test 1 funcion directa: contar_palabras=',text_processor.contar_palabras(texto))

print('#37 Test 2 funcion directa:remplazar_palabras=',text_processor.remplazar_palabras(texto,'Esto','mira'))

print('#37 Test 3 funcion directa:eliminar_palabras=',text_processor.eliminar_palabras(texto,'prueba'))


print('#37 Test usando función procesar_texto:')

textoii='Esto es una prueba de string ii, esto es una prueba de texto, si se repite'

print('#37 Test 1 función procesar_texto: contar_palabras=',text_processor.procesar_texto(textoii,'contar'))

print('#37 Test 2 función procesar_texto:remplazar_palabras=',text_processor.procesar_texto(textoii,'remplazar','esto','mira'))

print('#37 Test 3 función procesar_texto:eliminar_palabras=',text_processor.procesar_texto(textoii,'eliminar','prueba'))

# ==================================================
# Kata  -
#  38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada
#  por el usuario.
# ==================================================

#38 Opc 1:Programa para análisis de tramos horarios (Día/Tarde/Noche) comparando atributos de objetods datetime.
import datetime
def dia_tarde_noche():
    '''
    funcion para definir si es de día( incluido madrugada): 0h a 12h , tarde 12h a 19h, noche 19h to 24h.
    
        Args:
            input: usuario proporciona hora formato 24h HH:MM o 'now' si desea la hora actual. 

        Returns:
            str:'día' si es de 00:00 h  12:00 (incluye madrugada 0 a 6h)
                'tarde' si es de [12:00 a 19:00<
                'noche' si es de [19:00 a 12:00< 
        '''
    try:
        entrada=input('#38 Introduce la hora formato 24h hh:mm ejemplo: 23:15 o palabra "now"' \
        ' para capturar tu hora actual: ').lower().strip()
        if entrada=='now':
            hora=datetime.datetime.now()
        else:
            hora=datetime.datetime.strptime(entrada,'%H:%M')
        
        if 0<=hora.hour<12:
            return f'{hora.hour:02d}:{hora.minute:02d} es de  día' #02d para dos dígitos 
        elif 12<=hora.hour<19:
            return f'{hora.hour:02d}:{hora.minute:02d} es de tarde'
        else:
            return f'{hora.hour:02d}:{hora.minute:02d} es de noche'
        
    except ValueError:
        return 'Error:proporciona una hora válida. (ejemplo: 23:15)'


#38 Test Opción 1  
print(f"#38 Test Opc 1(obj), considerando esta hora : {dia_tarde_noche()}")

# ==================================================
# Kata  -
# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
# Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
# ==================================================
#39: Uso de if evaluar rangos.Opción de dar argumento en parámetros o por defecto con Input. 

def calificacion_texto(calificacion=None):
    '''
    Función donde se ingresa en parámetro o input la nota del alumno de 0 a 100 y devuelve la 
    calificación en texto'''
    try: 
        if calificacion is None:
        #si no hemos recibido parámetro solicita input
             calificacion=input('Ingresa la calificación de 0 a 100 del alumno:').strip()
        
        if not calificacion:
        #si la entrada en el input es vacía, devuelve mensaje. 
            return f'Vuelve a intentarlo.Ingresa una calificación válida'
        
        #convierte el string en float para la comparación 
        calificacion_validada=float(calificacion)
        if calificacion_validada<0 or calificacion_validada>100:
            return 'Proporciona calificación entre 0 y 100'
        
        if 0<=calificacion_validada<70:
            calificacion_texto='insuficiente'
        elif 70<=calificacion_validada<80:
            calificacion_texto='bien'
        elif 80<=calificacion_validada<90:
            calificacion_texto='muy bien'
        else:
            calificacion_texto='Excelente'
        
        return f'{calificacion_texto} ({calificacion_validada})'
    
    #si no es posible convertir en float, quiere decir que el valor no era válido. 
    except ValueError:
           # Si float() falla porque el usuario metió letras o nada.
            return f'Ingresa una calificación numérica válida entre 0 y 100'
    
#39 Test : 6 casos, 5 primeros con valor en el parámetro y el sexto para proporcinar input. 

print(f'Test #39  1.con parámetro en método, string=excelente:{calificacion_texto('excelente')}')
print(f'Test #39  2.con parámetro en método, valor=50 :{calificacion_texto(50)}')
print(f'Test #39  3.con parámetro en método, valor=70 :{calificacion_texto(70)}')
print(f'Test #39  4.con parámetro en método, valor=80 :{calificacion_texto(80)}')
print(f'Test #39  5.con parámetro en método, valor=90 :{calificacion_texto(80)}')
print(f'Test #39  6.sin parámetro en método,brindar un input :{calificacion_texto()}')

# ==================================================
# Kata  -
#  40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo" , "circulo" o
#  triangulo ) y datos (una tupla con los datos necesarios para calcular el área de la figura).
# ==================================================

#40 Función uso de if anidados, libreria math, formato de string de numeros, isinstance. 
import math

def area_figura(figura:str,datos:tuple):
    '''
    Función que calcula el área de la figura mencionada en el parámetro, 
    en base a sus 'datos' proporcionados.
        Args:
            - figura(str): elegir entre 'rectangulo','círculo','triangulo'
            - datos(tuple): medidas de la figura,la tupla debe contener 'n' medidas.
                            siendo 'n' en cada caso
                            'rectangulo': 2
                            'círculo':1 => agregar coma luego del número
                            'triangulo':3
        Returns:
            -area(float):area de la figura. 
         '''
    #validación de figura:
    figura_nor=figura.lower().strip()
    figuras_validas=['rectangulo', 'circulo', 'triangulo']
    #not in porque hay una lista de 'or' en lugar de if not directo
    if figura_nor not in figuras_validas:
        return f'{figura} no es un figura válida. Selecciona 1 opcion  entre{figuras_validas}.'
    
    #validación de longitud de tuple, si es correcta , retorna len_datos='ok'
    #con is instance para las dos posiciones de la tupla
    if figura_nor=='rectangulo' and len(datos)==2 and isinstance(datos[0], (int, float)) and isinstance(datos[1], (int, float)):
        area=datos[0]*datos[1]
    #con is instance y una list comprenhension
    elif figura_nor=='circulo' and len(datos)==1 and all(isinstance(n, (int, float)) for n in datos):
        area=math.pi*(datos[0]** 2)
    elif figura_nor=='triangulo'and len(datos)==3 and all(isinstance(n, (int, float)) for n in datos):
        #validacion triangulo_viable
        a, b, c = datos
        #a + b > c and a + c > b and b + c > a
        if (a+b>c) and (a+c>b) and (b+c>a):
            triangulo_viable=True
            #calculo de area paso 1:#semiperímetro s =(a + b + c)/2, paso 2:sqrt(s(s-a)(s-b)(s-c))
            #triangulo_semiperimetro
            s =(a + b + c)/2
            area=math.sqrt(s * (s - a) * (s - b) * (s - c))
        else: 
            return 'datos para triangulo no son viables, revisar que cumplan esta condición a + b > c and a + c > b and b + c > a'
    else:
        return 'revisar datos de figura: proporcionar las medidas requeridas'
    #formateamos el resultado con '.2f'  redondea y da formato que siepre tendra 2 decimales. 
    return f'area de {figura_nor} es :{area:.2f}'

#40 Test :
# 40.1 figura invalida
# 40.2 datos invalidos
# 40.3 Figura valida circulo
# 40.4 Figura valida rectangulo
# 40.5 Figura invalida triangulo
# 40.6 Figura valida triangulo
print(f'#40 Test 1 figura invalida:{area_figura('triangulito',(2,3,4))}')
print(f'#40 Test 2 datos invalidos:{area_figura('triangulo',(2,3))}')
print(f'#40 Test 3 Figura valida circulo:{area_figura('Circulo',(2,))}')
print(f'#40 Test 4 Figura valida rectangulo:{area_figura('rectanguLo',(2,3))}')
print(f'#40 Test 5 Figura invalida triangulo:{area_figura('triangulo',(2,3,5))}')
print(f'#40 Test 6 Figura valida triangulo:{area_figura('triangulo',(2,3,4))}')

# ==================================================
# Kata  -
# ## Kata 
# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el
# monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe hacer lo
# siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (es decir, mayor
# a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para llevar a cabo estas acciones en tu
# programa de Python.
# 
# ==================================================

#41 Condicionales, try, except, if else.

def monto_compra_final():
    precio_original=input('#41 ingrese el precio original de un artículo.')

    try:
        if float(precio_original)<=0:
            return f'#41 test Proporciona un precio mayor a cero'
        #Pedimos y validamos cupon descuento.
        tiene_cupon=input('#41 test: tiene un cupon de descuento? reply  true or false:')
        if tiene_cupon.lower().strip()=='true':
            cupon_descuento=input('#41 test: Ingrese el valor del cupon descuento:')
            if not cupon_descuento:
                 print(f'#41 test No has proporcionado un valor de descuento')
                 cupon_descuento_limpio=0
                
            else:
                cupon_descuento_limpio=float(cupon_descuento.strip())
            
            if cupon_descuento_limpio>0:
                precio_compra_final=(float(precio_original) - cupon_descuento_limpio) if (float(precio_original) - cupon_descuento_limpio) > 0 else 0
            
            else:
                 precio_compra_final=float(precio_original)
                    
        else:
            print(f'#41 test: No hay descuento válido, descuento debe ser >0')
            precio_compra_final=float(precio_original)

        return f'Importe_final: {precio_compra_final:.2f}'
    
    except ValueError:
        return '#41 test : Error: proporciona un  precio de compra válido'

#41 Test 

#test1 : ingresa string en lugar de numero.
#test2 : ingresa precio negativo.
#test3 : ingresa precio 40 y descuento true, negativo.
#test4 : ingresa precio 40 y descuento true,vacio
#test5 : ingresa precio 40 y descuento true, 10.
#test6 : ingresa precio 40 y descuento false

print(f'#41 test1 : ingresa string en lugar de numero=>{monto_compra_final()}')
print(f'#41 test2 : ingresa precio negativo.=>{monto_compra_final()}')
print(f'#41 test3 : ingresa precio 40, descuento true, -4=>{monto_compra_final()}')
print(f'#41 test4 : ingresa precio 40, descuento true, vacio=>{monto_compra_final()}')
print(f'#41 test5 : ingresa precio 40 y descuento true, 50.=>{monto_compra_final()}')
print(f'#41 test6 : ingresa precio 40 y descuento false.=>{monto_compra_final()}')

# ==================================================END