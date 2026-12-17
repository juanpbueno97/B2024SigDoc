# Base de Datos

La Base de Datos o DB (Data Base en inglés) es un conjunto de información perteneciente a un mismo contexto, ordenada de modo sistemático para su posterior recuperación, análisis y/o transmisión.  
Existen actualmente muchas formas de base de datos, va desde una biblioteca virtual hasta los bastos conjuntos de datos de información geográfica.

![Formas de bases de datos](./img/Base_de_datos/Formas%20de%20base%20de%20datos.png)

## ¿Cómo funcionan las bases de datos?

La contraparte de los datos y lo que hace funcionar estas Bases de Datos es el software, y no cualquier software, sino lo que es conocido como “Sistemas de Gestión de Bases de Datos” o DBMS por sus siglas en inglés (DataBase Management Systems), siendo estos diseñados teniendo en cuenta la forma sistemática en la que la información es guardada, pudiendo así hacer uso de la misma de forma rápida y eficaz.
Los Gestores de Base de datos más conocidos son MySQL, PostgreSQL, MSSQL (Microsoft SQL), SQLite, y la que utilizamos para implementar las que utilizamos en ArcGIS el IGM es MSSQL

![Gestores de bases de datos](./img/Base_de_datos/Gestores%20de%20Base%20de%20Datos.png)

##¿Qué es una base de datos geográfica (GDB)?

Es una forma de guardar los datos en una base de datos para tener alojada, tanto la información en si como su ubicación espacial, lo que dota a esta información de una gran flexibilidad y potencial para generar información derivada de la misma, a diferencia de como se trataba antiguamente la información geográfica (con los mapas impresos por ejemplo que eran para un cierto producto los datos y era difícil derivar nuevos productos)

## ¿Porque es bueno tratar los datos en una Geo Databen lugar de los típicos archivos?

Todo radica en 2 factores claves que son el manejo y reutilización más fácil de la información y el motor de base de datos con capacidades SQL que nos permitirán consultar y tratar los datos según esos mismos datos con filtros (haciendo uso de las consultas o Query).

![Base de datos geográfico](./img/Base_de_datos/Base%20de%20datos%20geográfico.png)

## Existen 2 tipos de Geo Database: Bases de datos basadas en Archivos (en el entorno de ArcGIS)

Geo Data Bases basadas en archivos (hay 2 tipos en ArcGIS)

+ GDB - File Geo Database (basada en archivos Binarios, propietaria de ESRI) 
+ MDB – Personal Geo Database (Basada en Microsoft Access)  

**Beneficios de las MDB**  

+ Fáciles de transportar (sobre todo la .mdb al ser un solo archivo)  
+ Transportan mas datos que solo los datos en si.

File Geo Database (.GDB) / Personal Geo Database (.MDB)

+ Las Geo Data Bases de archivo, son una buena forma de mover grandes cantidades de información de forma organizada.
+ Permiten trabajar de forma mucho mas optimizada sobre los datos ya que poseen mejor rendimiento y mas organización en los datos que los Archivos sueltos como Shape (“.Shp”).
+ Son ideales para respaldar información

![Tipos de Bases de datos](./img/Base_de_datos/Tipos%20de%20bases%20de%20datos.png)
![Diferencias entre GDB, MDB](./img/Base_de_datos/Diferencias%20entre%20GSDB,%20MDB.png)

## Bases de datos Multi-usuario

**Existen 2 tipos de Geo Databas: Bases de datos Multi-usuario (en el entorno de ArcGIS)**

+	Geo Data Base basadas en Servidores (hay 1 tipo en ArcGIS)
+	SDE - Spatial Database Engine – también Conocida como Base de datos Empresarial, esta requiere Infraestructura Dedicada (Servidores, y licencia de ArcGIS Server, además de Infraestructura de red para su aprovechamiento) 
**Bentajas**
+	Pensadas para la edición Multi-Usuario 
+	Tienen muchas mas función es que las de archivo (.GDB / .MDB) 
+	Pensadas para estar disponibles a través de red.

![Tipos Geo Database](./img/Base_de_datos/Tipos%20Geo%20Database.png)

## Spatial Database Engine / Enterprise Geo DataBase

+	ArcGIS las identifica con la extensión “. SDE”.
+	tienen un rendimiento de edición y visualizado un poco más variable que las basadas en archivo, porque depende de una infraestructura de datos (servidores y conexiones de interoperabilidad, pero pueden superar las basadas en Archivos).
+	Tiene capacidades que no tienen las de archivo como es la disponibilidad y la edición multiusuario, ya que están en un servidor, todos los operadores pueden ver y editar datos sobre el mismo servidor, reduciendo así (en un entorno de trabajo correcto claro) las posibles inconsistencias de datos, y permitiendo la reutilización de la información que al mismo tiempo se está actualizando, y todo controlado por un motor de base de datos.
+	En el IGM trabajamos con ArcGIS 10.3.1 y se utilizan bases de datos Empresariales gestionados por MSSQL en un servidor con Windows Server 2008 R2

## Estructura de una Geo DataBase

En el esquema de trabajo de ESRI (ArcGIS) las Geo DataBases se estructuran con 3 elementos fundamentales:

![Estructura de una Geo DataBase](./img/Base_de_datos/Estructura%20de%20una%20Geo%20DataBase.png)

## Partes de una Geo Database

### Dominios

+	Los Dominios son unas tablas con Datos y Claves que actúan como un filtro de información que nos permitirá guardar datos a través de su clave en lugar de su dato.  
+	Se puede guardar esos datos guardando por ejemplo el 1, en lugar de “Transitable todo el Año” si tuviéramos definido el Dominio que se ve más abajo, logrando entre otras cosas ahorrar espacio en disco, Mejorar el rendimiento de la Base de datos, Unificar los datos generando, más consistencia en los mismos, y por ende mejorando la capacidad de búsqueda de información.

![Dominios](./img/Base_de_datos/Dominios.png)

### Dataset

+	Los Datasets son como si fuesen “Carpetas” o “agrupaciones de datos”
+	Se usan para agrupar datos con condiciones similares y aplicarlas en él, como por ejemplo el Sistema de Referencia, Sistema de Proyección, la precisión de los datos, entre otras propiedades.
+	Sirven además como carpetas que tienen los datos dentro de la base de datos y en el IGM lo utilizamos para agrupar datos por Rubro o Tipo, por ejemplo, Cultura tiene todos los Datos de elementos creados por el hombre e Demarcación los datos de la los Limites.

### Datos o Features

+	“Los Datos o Features” son las capas de datos en sí.
+	Puede tener por ejemplo objetos geográficos, como el objeto de Calles, el de los Ríos, etc.,
+	Pero también pueden tener datos derivados o relacionados, como una tabla de datos relacionada, una conexión con otra base, las anotaciones de un objeto geográfico, etc.

## Creación de una File Geo Data Bases:

1.	Para crear una File Geo Data Base lo primero que hacemos es utilizar el Catálogo de Objetos desde ArcGIS, el mismo se puede abrir desde el botón en caso de que no esté abierto por defecto.  
![File Geo Data](./img/Base_de_datos/File%20geo%20Data.png) 

2.	Se hace clic derecho en la carpeta en la que se quiere crear la GDB, y se elige la opción “New o Nuevo” y el Botón del sub menú [   File Geodatabase] y ya tendremos una base de datos vacía.
![File Geo Data 2](./img/Base_de_datos/File%20geo%20Data%202.png) 

3.	Para crear los Datasets se hace clic derecho, pero seleccionando la BaseDeDatos.GDB, en el sub menú al hacer clic derecho, y se elige la opción “New o Nuevo” y el Botón del sub menú [ Facture Dataset… ] , y posteriormente la configuramos siguiendo los pasos del programa
Imagen (File geo Data 3)  
![File Geo Data 3](./img/Base_de_datos/File%20geo%20Data%203.png)

4.	Para crear las Features se hace clic derecho, pero seleccionando en la BaseDeDatos.GDB el Dataset en donde vamos a crear la Feature, en el sub menú al hacer clic derecho, y se elige la opción “New o Nuevo” y el Botón del sub menú [ Facture Class… ] , y posteriormente la configuramos siguiendo los pasos del programa  
![File Geo Data 4](./img/Base_de_datos/File%20geo%20Data%204.png)