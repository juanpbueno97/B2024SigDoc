# Servidor Apache HTTP
--------------------
## ¿Qué es un Servidor Apache?
El servidor HTTP Apache es un software de código abierto y gratuito, que durante años ha sido el software más utilizado por los servidores web, rivalizando actualmente con Nginx.

Además destaca por ser multiplataforma, siendo compatible con sistemas operativos como Linux, Window, IOS, Unix, etc..

Este seria el encargado de efectuar la comunicación del usuario y el servidor(página web).  

------------------

## Protocolo HTTP
El HTTP o HyperText Transfer Protocol es un protocolo de transferencia sobre el que se basa la red informática mundial (WWW). Funciona como base para los intercambios de datos realizados en la web, y mantiene una estructura basada en los clientes y servidores y orientada a transacciones.

La arquitectura del protocolo HTTP, implica que programas clientes como Firefox, Chrome, Opera y Robots, establezcan conexión y realicen peticiones de datos a programas servidores como Apache, Nginx, entre otros. Estas peticiones son gestionadas y contestadas por los servidores, a través de intermediarios denominados proxies.

El protocolo HTTP está apoyado sobre los servidores de conexión TCP/IP, donde el protocolo TCP es el encargado de mantener la comunicación y garantizar que el proceso de intercambio de datos se realice sin errores luego de que se haya establecido la conexión.  

------------------

## Como funciona un Servidor Apache
La función esencial del servidor Apache es servir las webs alojadas en el servidor a los diversos navegadores como Chrome, Firefox, Safari,…

Apache consigue que la comunicación entre el servidor web y el cliente web (usuario que solicita la información) sea fluida y constante.

Haciendo que cuando un usuario haga una petición HTTP a través de navegador para entrar a una web o URL específica, Apache devuelva la información solicitada a través del protocolo HTTP.  

---------------------

## XAMPP
XAMPP es un paquete de software libre, que consiste principalmente en el sistema de gestión de bases de datos MySQL, el servidor web Apache y los intérpretes para lenguajes de script PHP y Perl. El nombre es en realidad un acrónimo: X, Apache, MariaDB/MySQL, PHP, Perl.

En la instalación de XAMPP solo dejaremos activada la opción de instalar Apache. El resto de opciones pueden ser omitidas si ya cuentas con softwares que cumplan con sus funciones.

-----------------

### Interfaz
Al abrir XAMPP se verá un panel de control
Nota: Como solo se instaló Apache, se verán activos los botones correspondientes al mismo.

![Interfaz_XAMPP](./img/ServerApache/Interfaz_XAMPP.jpg)

----------------------

### Creación del servidor
Crear el servidor web se debe tocar el botón “Start”. 
Para comprobar que haya quedado bien se debe ingresar en el navegador web la IP de la computadora que corra el apache mas el puerto de salida de datos.

Ej: xxx.xxx.xxx.xxx:80

¿Cómo saber cuál es tu IP?

Tenga en cuenta que el apache va a tener alcance solamente a las computadoras que compartan la misma red que la computadora que ejecuta el apache además del mismo usuario que lo ejecutó.

Nota: El puerto que viene configurado por defecto en el Apache es el 80, un usuario puede ejecutar varios apaches desde una misma IP pero no desde el mismo Puerto, por lo que si se va a trabajar con varios apaches se debe cambiar el puerto de salida por cada apache creado. 

-----------------

### Configuración del servidor
Para que el apache imprima en pantalla la información que deseamos necesitamos configurar la ruta hacia los archivos de nuestra página (el build) y darle salida por un puerto que esté libre de trafico de datos.  

----------------

#### Htdoc(ruta)
+   La carpeta que contiene los datos para el servidor deben estar dentro de la carpeta “htdoc” dentro de los archivos de la instalación de XAMPP. 

Nota: La ruta por defecto es C:\xampp\htdocs

+   En el XAMPP abrir Config/Apache (httpd.config), se abrirá un archivo bloc de notas.

![ir_Apache_Config_XAMPP](./img/ServerApache/ir_ApacheConfig_XAMPP.png)

+   En el bloc de nota se va a ver un montón de información que en su mayoría no va a ser de interés. Necesitamos ir a la línea de DocumentRoot. Ahí debemos escribir la ruta hacia nuestros archivos dentro de la carpeta “htdoc” en los campos DocumentRoot y en <Direcotry>. 
Nota: Se puede buscar palabra presionando Ctrl+B y la ruta se expresa dentro de comillas dobles “”. 

![htdocs](./img/ServerApache/htdoc.jpg)

--------------------

#### Listen(Puerto)
Para configura el puerto tenemos que buscar el campo “Listen” en el Bloc de notas de las configuraciones del apache y cambiarlo por el puerto deseado.
Nota: se pueden filtrar palabras presionando Ctrol+B

![Listen](./img/ServerApache/listen.jpg)

-----------------

#### Iniciar servidor
Con las configuraciones previas terminadas. Le da mos “Star” en la fila del Apache dentro del XAMPP.

![Start_XAMPP](./img/ServerApache/Start.png)

La consola del XAMPP notificará que la misma está corriendo. Ahora vamos al navegador, escribimos la IP mas el puerto y mostrará nuestra página.

![Pagina](./img/ServerApache/Pagina.jpg)

----------------------

##  Extras
### ¿Cómo saber mi IP?
+   Abrir CMD
+   Escribir "ipconfig" en el CMD
+   Buscar campo
```
Dirección IPv4. . . . . . . . . . . . . . : xxx.xxx.xxx.xxx
```
-------------------
### Base 2014
A la fecha la arquitectura de Base 2014 no soporta el apache de XAMPP además de los repositorios de GitHub

-------------------
### Base 2024
A espera de probarlo.

--------------------

