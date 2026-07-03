#########################################################################################
# Clínica Veterinaria
# Servicios = [nombre servicio, categoría, duración min, nivel urgencia, especialista, requiere ayuno previo]
servicios = {
    'S01': ['Consulta General', 'Medicina', 30, 'Baja', 'Dra. Inés Ruiz', False], 
    'S02': ['Cirugía Mayor', 'Cirugía', 120, 'Alta', 'Dr. Hugo Silva', True],
    'S03': ['Limpieza Dental', 'Estética', 60, 'Media', 'Dra. Inés Ruiz', True],
    'S04': ['Radiografía Digital', 'Diagnóstico', 40, 'Media', 'Dr. Hugo Silva', False],
    'S05': ['Vacunación Anual', 'Prevención', 15, 'Baja', 'Dra. Inés Ruiz', False]
}

# Comercial_Servicios = [valor servicio, cupos diarios disponibles]
comercial_servicios = {
    'S01': [140000, 5],  #clave numeros de la izquierda
    'S02': [85000, 8],
    'S03': [100000, 10],
    'S04': [130000, 14],
    'S05': [96000, 8]
}

######################################################################
#validaciones
def validarCodigo(codigo):
    if len(codigo.strip())==3:
        return True
    return False
def validarNombre(nombre):
    if len(nombre.strip())>=2:
        return True
    return False
def validaCategoria(cate):
    if len(cate.strip())>=5:
        return True
    return False
def validaDuracion(dura):
    try:
        d=int(dura)
        if d>=10 and d<=90:
            return True
        return False
    except:
        return False
def validaNivel(nivel):
    if nivel.lower() in ('bajo','medio','alto'):
        return True
    return False

def validaDoctor(doctor):
    if len(doctor.strip())>=2:
        return True
    return False
def validaAyuno(ayuno):
    if ayuno.lower() in ('s','n'):
        return True
    return False
def validaPrecio(precio):
    try:
        p=int(precio)
        if p >=10000 and p<=180000:
            return True
        return False
    except:
        return False
def validarCupos(cupos):
    try:
        c=int(cupos)
        if c>0:
            return True
        return False
    except:
        return False
    
def agregar(codigo,servicio,serv,cate,dur,nivel,doctor,ayuno,precio,cupos):
    if codigo.upper() in servicios:
        return False
    
    if ayuno.lower()=='s':
        ayuno_servicio=True
    else:
        ayuno_servicio=False
        
    servicios[codigo]=[servicios][codigo]=[serv,cate,int(dur),nivel,doctor,ayuno_servicio]
    comercial_servicios[codigo]=[int(precio),int(cupos)]
    print(servicios)
    print(comercial_servicios)
    return True

    
            
        



#################################################################
#funciones
def sumar_servicios_por_nivel(nivel):
        suma=0
        for clave,valor in servicios.items(): #valor es todo lo que esta dentro de la clave, y punto itens separa por clave y valor
            if valor[3].lower()==nivel.lower(): #posicion 3 es nivel, minuscula y nivel en esta linea es el dato que pone la persona
                suma += comercial_servicios[clave][0]
            if suma==0:
                print("no existen servicios con este nivel")
        else:
            print(f"la suma de servicios del nivel {nivel} es {suma}")
            
            
def litsado_servicio_rango_precio(minimo,maximo):
    lista=[]
    for clave,valor in comercial_servicios.items():
        if valor[0]>=minimo and valor[0]<=maximo and valor[1]>0:
            nombre= servicios[clave][0]
            doctor=servicios[clave][4]
            lista.append([nombre +"-"+doctor])
    if len(lista)>0:
        lista.sort()
        print(lista)
    else:
        print("no existen servicios entre los valores")
    
    
def actualizar_precio(codigo,nuevo_precio):
    if codigo in comercial_servicios:
        comercial_servicios[codigo][0][0]=nuevo_precio
        return True
    return False

######################################################################
#MENÚ
def menu():
    print("===clinica veterinaria===")
    print("1. sumar de servicios por nivel")
    print("2. listado de servicios por rango de precios")
    print("3.actualizar precios")
    print("4. agregar servicio")
    print("5. eliminar servicio")
    print("6. visualizar los datos")
    print("7.salir")

def seleccione():
    try:
        op=int(input("seleccione: "))
        return op
    except:
        return 0  #return devuelve a un numero distinto del numero del menu,
    #puede ser cualquier otro numero op incorrecta, nos lleva a op invalida case_:

while True:
    menu()
    op=seleccione()
    match op:
        case 1:
            while True:
                nivel=input("ingrese el nuvel")
                sumar_servicios_por_nivel(nivel)
                resp=input("desea repetir el proceso?(s/n):").lower
                if resp=='n':
                    break
        case 2:
            while True:
                try:
                    minimo=int(input("ingrese el valor maximo:"))
                    maximo=int(input("ingrese el valor maximo:"))
                    if minimo<maximo and minimo>0:
                        litsado_servicio_rango_precio(minimo,maximo)
                except:
                    print("ingrese solo valores numericos")
                    resp=input("desea repetir el proceso?(s/n):").lower
                    if resp=='n':
                        break
        case 3:
            while True:
                try:
                    codigo=input("ingrese codigo que desea actualizar:")
                    precio=int(input("ingrese precio:"))
                    if precio>0:
                        resp= actualizar_precio(codigo,precio)
                        if resp==True:
                            print("no actualizo")
                    else:
                        print("el precio debe ser superior a cero")
                except:
                    print("ingrese un precio numerico")
                resp=input("desea repetir el proceso?(s/n):").lower()
                if resp=='n':
                    break
        case 4:
            codigo=input("ingrese codigo:").upper()
            if validarCodigo(codigo)==False:
                print("codigo incorrecto")
                continue
            servicio=input("ingrese servicio:")
            if validarNombre(servicio)==False:
                print("el servicio no puede estar vacio")
                continue
            cate=input("ingrese categoria:")
            if validaCategoria(cate)==False:
                print("la categoria es incorrecta")
                continue
            duracion=input("ingrese duracion: ")
            if validaDuracion(duracion)==False:
                print("duracion entre 10 y 90")
                continue
            nivel=input("ingrese el nivel:")
            if validaNivel(nivel)==False:
                print
                
                
                
        case 7:
            break

