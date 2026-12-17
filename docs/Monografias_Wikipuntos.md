#Monografías de Wiki Puntos

##Introducción

Preparar una base de datos con los metadatos necesarios de la monografias, para q desde la app web puedan ser descargados x los usuarios. Y wikipuntos es un sistema.

##Lista de software

1.  GitHub Desktop
2.  KeePass
3.  FileZilla
4.  PgAdmin (La versión de navegador tiene login propio)

##Requisitos necesarios

1.	Cuenta en GitHub para acceder al repositorio MasterKey.
2.	Contraseña para acceder a las contraseñas de KeePass.
3.	Ip y credenciales necesarias para ingresar a la base de datos con FileZilla en el servidor Linux.

##Procedimiento

###GitHub Desktop
Ingresar al repositorio [MasterKey](https://github.com/SIG-IGM/MasterKey "MasterKey"), para ellos se necesita autorización del IGM. Una vez obtenido el acceso se debe abrir GitHub Desktop y clonarlo en tu Pc.

Durante el proceso de clonar los archivos se solicitará una ruta deseada, en esa ruta aparecerá una carpeta con el software KeePass (también se requiere permiso de escritura en la dirección donde se clone el repositorio).

###KeePass
KeePass Password Safe es un gestor de contraseñas que permite proteger las distintas contraseñas de forma segura. Ocupamos este software para gestionar el acceso al PostgreSQL entre otros servicios que requieran credenciales.

####Login PgAgmin
Ingresar desde el navegador a la IP [http://10.1.1.52/pgadmin4/login](http://10.1.1.52/pgadmin4/login), aparecerá la página de gestión de base de datos, solicitará el usuario y contraseña que se encuentran en KeePass.

![pgAdmin_Login](./img/Apache/pgadminLogin.png)

####Login KeePass
Abrir KeePass y entramos ingresando la contraseña maestra.

![KeePass_Login](./img/Apache/KeePass%20Login.jpg)

###Ruta a las Contraseñas
Buscar en el fichero a la izquierda “Archivos.igm.gub.uy”. (IGM/Reportes de Incidentes Ejército/Visualizadores)

![KeePass_Ficheros](./img/Apache/KeePass%20Ficheros.png)

###Perform Auto-Type
Buscar la contraseña PgAdmin – 10.1.1.52 (archivos.igm.gub.uy)

Click derecho y Perform Auto-Type, esta opción autocompletará el usuario y contraseña en cualquier software en cuestión cuando éste seleccionado el primero campo de datos (ej. El campo usuario) del formulario.

![Perform_AutoType](./img/Apache/Auto-Type.png)

##FileZilla
FileZilla es un software de transferencia de archivos (FTP) que es un protocolo de red estandarizado que se utiliza para transferir archivos entre un cliente y un servidor a través de Internet o cualquier otra red TCP/IP.

###Conexión al servidor
Ingresar credenciales de la base de datos del servidor yendo a la opción “Abrir Gestor de Sitios”.

![Abrir_Gestor_de_Sitios](./img/Apache/Abrir%20Gestor%20de%20Sitios.png)

###Credenciales del servidor
1.  Protocolo: SFTP – SSH File Transfer Protocol.
2.  Servidor: 10.1.1.52
3.  Usuario y contraseña se carga desde el KeePass siendo la key “Linux Root - 10.1.1.52 (Archivos.igm.gub.uy)”

![Gestor_de_sitios](./img/Apache/Gestor%20de%20Sitios.png)

###Interfaz FileZilla
Una vez dentro se ven dos módulos que están partidos a la mitad, la parte superior es el navegador de directorios y el inferior muestra los ficheros dentro del mismo. El módulo izquierdo muestra la computadora del usuario y la derecha el servidor.

![Modulos_Directorios_Ficheros](./img/Apache/modulos%20directorios%20ficheros.png)

Buscar las monografías en el servidor (Ruta: /home/administrador/github/descargas-controladas/DownloadableFiles)

Una vez se está a la vista los archivos de “DowloadbleFiles”, estos servirán de referencia para completar en el base de datos los campos correspondientes con el nombre o la información que se requiera.

##PgAdmin (Gestor de Base de Datos)
PgAdmin se utilizará para manejar la base de datos, agregar los campos necesarios a cada Monografía y actualizarlos, para que puedan ser utilizados por el GeoServicio. Lo que se necesita hacer es insertar campos utilizando código SQL, cada campo mantendrá los tipos de datos ya establecidos en la tabla pero falta agregar las monografías del servidor.

1.  Ingresar con las coordenadas del KeePass.
2.  ###Conexión al servidor
Conectarse al servidor haciendo doble click en “Servers  (1)”. Se abrirá una ventana la cual ingresaras la contraseña de KeePass “postgres - PostgresSQL - 10.1.1.52 (Archivos.igm.gub.uy)”
![PgAdmin_Server](./img/Apache/PgAdmin%20Server.jpg)
3.  ###Buscar tabla
Ahora buscar la base de datos correspondientes a las Monografías de WikiPuntos, en este caso la ruta es “Servers(1)/descargas/Bases de Datos(2)/Downloads/Esquemas/public/Tablas (2)/file_data” 
![RutaFileData](./img/Apache/RutaFileData.jpg)
4.  ###Abrir tabla
Para eso dar click derecho en (file_data/Ver Editar Datos/Todas las Filas)
![PgAdminTodasLasFilas](./img/Apache/pgadminTodasLasFilas.png)
5.  ###Distribución de PgAdmin
La distribución del PgAdmin tiene un explorador para llegar a las bases de datos, las tablas con los datos crudos y una consola que opera con código SQL con la cual se podrá hacer una gran variedad de ediciones a la tabla de forma automática.
![PgAdmin_Explicacion](./img/Apache/pgadmin_Explicacion.png)
6.  ###Abrir herramienta de consulta
Ahora abriremos la opción de Herramienta de consultas, la utilizaremos para crear los nuevos campos en la tabla de la base de datos con código SQL.
![PgAdmin_Herramientas_de_consulta](./img/Apache/pgadmin_Herramienta%20de%20consulta.png)
7.  ###Interfaz herramienta de consulta
Se abrirá una nueva pestaña con una interfaz parecida a la anterior, pero aquí es donde se van a crear los nuevos datos. Lo que se hará es escribir la consulta SQL en el Panel de comandos para que escriba nuevos datos en la base “file_data” anterior.
![PgAdmin_Explicacion](./img/Apache/PgAdmin_Herramientas de Consulta 2.png)
8.  ###Comando SQL
Primero se escribe el comando SQL, segundo se da al botón Play para que ejecute el código y tercero la consola confirmará la buena ejecución del código o el error del mismo.
![SQL_Expliación](./img/Apache/SQL%20Expliación.png)
###Explicación del comando SQL
+	INSERT: se utiliza para insertar nuevos registros en una tabla.
+	INTO: se utiliza para especificar la tabla en la que se van a insertar los datos.
+	public.file_data(): esta es la cita a la tabla a trabajar, y dentro de los paréntesis se especifican las columnas que definen la información a ingresar, siendo estas separadas por comas. Ej. INSERT INTO tabla (columna1, columna2, ..., columnaN)
+	Values(): es el comando utilizado para definir los valores de las tablas. Se ingresan dentro de los paréntesis manteniendo el mismo orden utilizado en public.file_data(). Los valores deben coincidir con el tipo de variable ingresándole los textos dentro de comillas simples (ej. ‘texto’).
9.  ###Actualizar los datos
Para finalizar el proceso de agregar un elemento. Volvemos a la pestaña de la tabla, se oprime el botón PLAY (Execute/Reresh) y debería aparecer en la tabla el elemento creado.
![SQL_Final](./img/Apache/SQL%20Final.png)
----------
##Extras
###Cómo BORRAR elementos de la tabla
En el Panel de Comando SQL se debe poner el código:
```
DELETE FROM tabla WHERE (condición) 
```
Ejemplo:
```
DELETE FROM public.file_data WHERE id=110
```


###Cómo EDITAR un campo de la tabla
Para la edición de campos que por alguna razón tengan errores, dar doble click al campo que se desee editar, se desplegará un cuadro con el puntero listo para escribir.
![Editar_Campo](./img/Apache/Editar_campo.jpg)
