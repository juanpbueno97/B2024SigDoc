# Instalación Geo Server

GeoSpatial Techno es una startup centrada en información geoespacial que ofrece cursos de aprendizaje electrónico para mejorar el conocimiento de los usuarios, estudiantes y otras startups de información geoespacial. El principal enfoque de esta startup es proporcionar una formación especializada válida y de calidad en el campo de la información geoespacial.

## Métodos de instalación de GeoServer: “Windows Installer” y “Web Archive”

Si quieres acceder al tutorial completo simplemente haz clic en el enlace. ([https://youtu.be/G47vV2od4yc](https://youtu.be/G47vV2od4yc))

GeoServer se puede instalar en diferentes sistemas operativos, ya que es una aplicación basada en Java. Puede ejecutarlo en cualquier tipo de sistema operativo para el que exista una máquina virtual Java. La velocidad de GeoServer depende en gran medida del Java Runtime Environment (JRE) elegido. Las últimas versiones de GeoServer se prueban tanto con OracleJRE como con OpenJDK. Estas versiones son:  

+ Java 17 para GeoServer 2.23 y superiores
+ Java 11 para GeoServer 2.15 y superiores
+ Java 8 para GeoServer 2.9 to GeoServer 2.22
+ Java 7 para GeoServer 2.6 to GeoServer 2.8
+ Java 6 para GeoServer 2.3 to GeoServer 2.5
+ Java 5 para GeoServer 2.2 y anteriores

Pero debe recordarse que las versiones anteriores no son compatibles y no recibirán correcciones ni actualizaciones de seguridad, y contienen vulnerabilidades de seguridad conocidas que no han sido parcheadas, así que serán usadas bajo responsabilidad del usuario. Esto es cierto tanto para GeoServer como para el propio Java.

Hay muchas formas de instalar GeoServer en su sistema. Este tutorial cubrirá los dos métodos de instalación más utilizados en Windows.

+ Windows Installer
+ Web Archive

## Windows installer

El instalador de Windows proporciona una manera fácil de configurar GeoServer en su sistema, ya que no requiere editar archivos de configuración ni configuraciones de línea de comandos.

### Instalación

+ GeoServer requiere que se instale un entorno Java (JRE) en su sistema, disponible en Adoptium (https://adoptium.net/es/) para Windows Installer o proporcionado por su distribución de sistema operativo. Para obtener más información, consulte este enlace: ([https://docs.geoserver.org/latest/en/user/installation/index.html#installation](https://docs.geoserver.org/latest/en/user/installation/index.html#installation))

Considere la arquitectura del sistema operativo y los requisitos de memoria al seleccionar un instalador de JRE. La versión Java de 32 bits está restringida a 2 GB de memoria, mientras que se recomienda la versión de 64 bits para una memoria óptima del servidor. La utilización de JAI con JRE de 32 bits puede mejorar el rendimiento de la generación de resultados WMS y las operaciones ráster.

+ Instalar JRE siguiendo la configuración predeterminada y complete exitosamente la instalación.
+ Navegar hasta GeoServer.org y descargar la versión deseada de GeoServer.
+ Iniciar el instalador de GeoServer y aceptar la licencia.
+ Ingresar la ruta a la instalación de JRE y continuar con la instalación. El instalador intentará completar automáticamente este cuadro con un JRE si lo encuentra, pero de lo contrario tendrá que ingresar esta ruta manualmente.
+ Proporcionar los detalles necesarios como el directorio de datos de GeoServer, las credenciales de administración y la configuración del puerto.
+ Revisar las selecciones, instalar GeoServer e inicar manualmente o como un servicio.
+ Finalmente, navegar hasta localhost:8080/geoserver (o donde haya instalado GeoServer) para acceder a la interfaz de administración web de GeoServer.

## Web Archive

GeoServer está empaquetado como un archivo web (WAR) para ser usado con un servidor de aplicaciones como Apache Tomcat o Jetty. Se ha probado principalmente utilizando Tomcat, al igual que el servidor de aplicaciones recomendado. Hay razones para instalarlo, ya que es ampliamente utilizado, está bien documentado y es relativamente sencillo de configurar. GeoServer requiere una versión actualizada de Tomcat (7.0.65 o posterior) que implemente Servlet 3 y procesamiento de anotaciones. Se sabe que otros servidores de aplicaciones funcionan, pero no están garantizados.

### Instalación

+ Asegurarse de tener un JRE instalado en su sistema, luego descargar Apache Tomcat desde su sitio web (https://tomcat.apache.org). Para el paquete de instalación de Windows, desplazarse hacia abajo y elegir la opción Instalador de servicios de Windows de 32 bits/64 bits.
+ Configurar Tomcat seleccionando componentes, configurando un nombre de usuario y contraseña y especificando la configuración de la memoria. Entonces, antes de iniciar el servicio Tomcat, debe configurarse los ajustes de memoria que utilizará Java VM. Para hacerlo, abrir Tomcat9w desde la carpeta bin, luego hacer click en la pestaña Java. En esta pestaña se puede realizar la configuración de los ajustes de la memoria, incluidos los tamaños inicial y máximo del grupo de memoria. Los valores recomendados son 512 Mb para el grupo de memoria inicial y 1024 Mb para el grupo de memoria máxima.
+ Iniciar el servicio Tomcat y verificar su funcionalidad, luego en el navegador ingresar localhost:8080 y obtener la página web de Tomcat9.
+ Navegar hasta GeoServer.org y la página de descarga. Seleccionar Web Archive en la página de descarga de la versión de GeoServer que se desea descargar.
+ Implementar el archivo web de GeoServer como se haría normalmente. A menudo, todo lo que es necesario es copiar el archivo GeoServer.war al directorio de aplicaciones web de Tomcat y luego la aplicación se implementará automáticamente.
+ Ahora, para acceder a la interfaz de administración web, abrir un navegador, dirigirse hasta localhost:8080 y presionar el botón Manager App. Ingresar el nombre de usuario y contraseña de apache tomcat. Hacer click en el botón de inicio del GeoServer. Una vez que haya comenzado, hacer click en el enlace GeoServer. Esto lo llevará a la página web de GeoServer.

## Desinstalación

Detener la aplicación del contenedor. Eliminar la aplicación web GeoServer del directorio de aplicaciones web de la aplicación contenedora. Generalmente esto incluirá el archivo GeoServer.war así como un directorio GeoServer.

## Diferencias entre GEOSERVER.war y GEPSERVER.exe?

+ El instalador NSIS 'GeoServer.exe' registra GeoServer como un servicio de Windows, que utiliza el servidor de aplicaciones Jetty para ejecutar GeoServer. 'GeoServer.war' es un paquete de archivo web independiente de la plataforma que se puede implementar en su propio servidor de aplicaciones (se recomienda Apache Tomcat). Usar el instalador 'GeoServer.exe' es una forma confiable de configurar GeoServer como un servicio en segundo plano de Windows. La desventaja es que el servidor de aplicaciones Jetty incluido se administra mediante archivos de texto (jetty.ini) una vez instalado.
+ Se proporciona el uso del archivo web 'GeoServer.war' para instalarlo en el propio servidor de aplicaciones (se recomienda Apache Tomcat). Un único servidor de aplicaciones puede admitir varias aplicaciones web, lo que permite ejecutar GeoServer junto con la propia aplicación web Java.

Documentación extraida de: [geoserver.org](https://geoserver.org/tutorials/2023/11/30/geospatial-techno.html)