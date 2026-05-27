# TUPLAS EN PYTHON
#Byron Bolaj

# DEFINIMOS TUPLAS CON LOS NOMBRES DE EMPLEADOS PRESENTES POR DÍA
lunes = ("Cuc", "Cuñado", "Cris")
martes = ("Eddy", "MArk", "Suy")
miercoles = ("Chicoy", "Checha", "Canche")
jueves = ("Primo", "Diego", "pibodi")
viernes = ("BAten", "Mateo", "Kaibil")

# SOLICITAMSO AL USUARIO EL NOMBRE DEL EMPLEADO A REVISAR
nombre = input("\n📠 Ingrese el nombre del empleado para revisar su asistencia: ")

# INICIALIZAMOS EL CONTADOR DE DIAS PRESENTES
presente = 0

# VERIFICAMOS SI EL EMPLEADO ESTUVO PRESENTE CADA DIA
if nombre in lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1

# MOSTRAMOS CUANTOS DIAS AISSTIO EL EMPLEADO
print(f"📝 {nombre} asistio {presente} dias esta semana")