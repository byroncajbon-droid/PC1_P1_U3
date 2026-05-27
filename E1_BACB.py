# TUPLAS EN PYTHON
#Byron Bolaj

# CREAMOS UNA TUPLA CON LOS NOMBRES DE EMPLEADOS AUTORIZADOS
empleados_autorizados = ("Mark", "Cuc", "Chicoy", "Cuñao", "Cris", "Primo", "Canche", "Pibodi", "Byron", "Diego")

# MENSAJE DE BIENVENIDA AL SISTEMA
print("🔓 Verificación de acceso al sistema")

# SOLICITAMOS EL NOMBRE DEL USUARIO
nombre = input("Ingrese su nombre: ")

# VERIFICAMOS SI EL NOMBRE ESTA DENTRO DE LA TUPLA
if nombre in empleados_autorizados:
    # SI ESTA, DAMOS ACCESO
    print(f" 🔑 Acceso concedido a {nombre}")
else:
    # SI NO ESTA, DENEGAMOS ACCESO
    print(" 🔏 Acceso denegado. Usuario no autorizado")