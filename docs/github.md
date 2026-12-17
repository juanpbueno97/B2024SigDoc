# GitHub

## ¿Qué es GitHub?

GitHub es una plataforma de alojamiento, propiedad de Microsoft, que ofrece a los desarrolladores la posibilidad de crear repositorios de código y guardarlos en la nube de forma segura, usando un sistema de control de versiones llamado Git.  

GitHub es una plataforma de alojamiento, propiedad de Microsoft, que ofrece a los desarrolladores la posibilidad de crear repositorios de código y guardarlos en la nube de forma segura, usando un sistema de control de versiones llamado Git.  

GitHub está basada en el sistema de control de versiones distribuida de Git, por lo que se puede contar con sus funciones y herramientas, aunque GitHub ofrece varias opciones adicionales y su interfaz es mucho más fácil de manejar, por lo que no es absolutamente necesario que las personas que lo usan tengan un gran conocimiento técnico.  

**Ventajas:**  

+ GitHub permite alojar proyectos en repositorios de forma gratuita
+ Brinda la posibilidad de personalizar tu perfil en la plataforma
+ Los repositorios son públicos por defecto. Sin embargo, GitHub permite también alojar tus proyectos de forma privada
+ Puedes crear y compartir páginas web estáticas con GitHub Pages
+ Facilita compartir tus proyectos de forma más fácil y crear un portafolio
+ Te permite colaborar para mejorar los proyectos de otros y a otros mejorar o aportar a los tuyos
+ Ayuda reducir significativamente los errores humanos y escribir tu código más rápido con GitHub Copilot

## Cómo instalar GitHub Desktop

Se puede instalar GitHub Desktop en los sistemas operativos compatibles, lo cual incluye actualmente las macOS 10.13 o posterior y Windows 10 de 64 bits o posterior. Si tienes una cuenta en GitHub o en GitHub Enterprise, puedes conectar tu cuenta a GitHub Desktop.  

Puedes instalar GitHub Desktop en Windows 10 de 64 bits o posterior.  

1. Ir a la página de descarga de GitHub Desktop. ([https://desktop.github.com/](https://desktop.github.com/))
2. Haz clic en Descargar para Windows. (Download for Windows)
3. En la carpeta Downloads del equipo, haz doble clic en el archivo descargado de configuración de GitHub Desktop .
4. GitHub Desktop se ejecutará después de que se complete la instalación.

## Cómo crear una cuenta

Para comenzar con GitHub se necesitará crear una cuenta personal que es gratuita y verificar el email. Cada persona que use GitHub tendrá su cuenta personal, que oficia como identidad en GitHub junto con su nombre de usuario y perfil.
Luego se podrá explorar para ver las diferentes ofertas que brinda GitHub en caso de requerir y decidir cambiar el plan.  

**Para crear la cuenta deben seguirse los siguientes pasos:**

+ Dirigirte a ([https://github.com/](https://github.com/.))
+ Click en Sign up.
+ Completar los campos para crear la cuenta

Durante el registro se te pedirá que verifiques la dirección de correo electrónico que ingresaste. Sin hacerlo no estará completo y no se podrá acceder a algunas funciones básicas como crear repositorios.

## Cómo crear un repositorio

Puede almacenar distintos proyectos en repositorios de GitHub, incluidos proyectos de código abierto. Con los proyectos de código abierto, se puede compartir el código para mejorar el software y hacerlo más fiable. Pueden utilizarse los repositorios para colaborar con otros y rastrear tu trabajo.

1. En la esquina superior derecha de cualquier página, seleccionar + y luego hacer click en Nuevo repositorio.
2. Escribir un nombre corto y fácil de recordar para el repositorio pero que no sea genérico para que no sea sencilla la confusión con otros repositorios.
3. Opcionalmente, puede agregar una descripción del repositorio.
4. Elegir la visibilidad del repositorio.
5. Seleccione Initialize this repository with a README (Inicializar este repositorio con un archivo Léame).
6. Hacer click en Create repository (Crear repositorio).

Una vez creado el repositorio, se inicializa con un archivo Readme. Los archivos Readme son un buen lugar para describir el proyecto con más detalle o bien agregar documentación, como instrucciones de instalación o uso del proyecto. El contenido del archivo Readme se muestra automáticamente en la página principal del repositorio.

**Para confirmar un cambio en el Readme:**

1. En la lista de archivos del repositorio, seleccione README.md.
2. En la esquina superior derecha de la vista de archivos, haz clic en el ícono de lápiz para abrir el editor de archivos.  

    + En el cuadro de texto, escribir lo que se considere relevante que amerite estar en el archivo Readme
    + Encima del nuevo contenido, hacer clic en Vista previa (Preview).
    + Revisar los cambios que realizaste en el archivo. Si seleccionas Mostrar diferencia (Show diff), verás el contenido nuevo en verde.
    + Hacer click en “Confirmar cambios…”.
    + En el campo de "Mensaje de confirmación", escribir un mensaje de confirmación corto y significativo que describa la modificación que se hizo en el archivo.
    + Debajo de los campos para el mensaje de confirmación, decidir si se desea agregar la confirmación a la rama actual o a una rama nueva. Si tu rama actual es la rama predeterminada, debes elegir crear una nueva rama para tu confirmación y después crear una solicitud de extracción.
    + Hacer click en Confirmar cambios o Proponer cambios.

## Clonar un repositorio

Es posible clonar un repositorio de GitHub.com en el equipo local o en un codespace, para que sea más fácil corregir conflictos de combinación, agregar o quitar archivos e insertar confirmaciones más grandes. Al clonar un repositorio, se copia el repositorio de GitHub.com en la máquina local o en una máquina virtual remota cuando se crea un codespace.  

Clonar un repositorio extrae una copia íntegra de todos los datos del repositorio que GitHub.com tiene en ese momento, incluidas todas las versiones de cada archivo y carpeta del proyecto. Se puede insertar los cambios en el repositorio remoto en GitHub.com o extraer los cambios de otras personas desde GitHub.com.  

### Pasos para clonar un repositorio:

1. En GitHub.com, navegar a la página principal del repositorio.
2. Sobre la lista de archivos, hacer clic en <> Código.
3. Copiar la dirección URL del repositorio.
4. Abrir Git Bash.
5. Cambia el directorio de trabajo actual a la ubicación en donde quieres clonar el directorio.

### Clonar desde GitHub Desktop

Los repositorios de GitHub son remotos. Puedes clonar o bifurcar un repositorio con GitHub Desktop para crear un repositorio local en tu computadora.  

Puedes crear una copia local de cualquier repositorio de GitHub al que tengas acceso si lo clonas. Si un repositorio te pertenece o si tienes permisos de escritura en él, puedes sincronizar la ubicación local y remota del mismo.  

Cuando clonas un repositorio, cualquier cambio que subas a GitHub afectará al original. Para hacer cambios sin afectar al proyecto original, puedes crear una copia separada si bifurcas el repositorio. Puedes crear una solicitud de cambios para proponer que los mantenedores incorporen los cambios de tu bifurcación en el repositorio ascendente original.  

Cuando intentas utilizar GitHub Desktop para clonar un repositorio en el que no tienes acceso de escritura, GitHub Desktop te pedirá crear una bifurcación automáticamente. Puedes elegir utilizar tu bifurcación para contribuir con el repositorio ascendente original o trabajar independientemente en tu propio proyecto. Cualquier bifurcación existente estará predeterminada para contribuir con cambios hacia su repositorio ascendente. Puedes modificar esta elección en cualquier momento.  

Pasos para clonar un repositorio:  

+ En el menú File, haga clic en Clone Repository.
+ Haz clic en la pestaña que corresponde a la ubicación del repositorio que deseas clonar. También puede hacer clic en URL para especificar manualmente la ubicación del repositorio.
+ En la lista de repositorios, haz clic en el repositorio que quieras clonar.
+ Para seleccionar el directorio local en el que quieres clonar el repositorio, junto al campo "Ruta de acceso local", haz clic en Elegir... y ve al directorio.
+ En la parte inferior de la ventana "Clonar un repositorio", haz clic en Clonar.

Puedes bifurcar un repositorio en GitHub.com o en GitHub Desktop.En GitHub Desktop, si intentas clonar un repositorio al que no tienes acceso de escritura, se crea automáticamente una bifurcación.  

1. En el menú File, haga clic en Clone Repository.
2. Haz clic en la pestaña que corresponde a la ubicación del repositorio que deseas clonar. También puede hacer clic en URL para especificar manualmente la ubicación del repositorio.
3. En la lista de repositorios, haz clic en el repositorio que quieras clonar.
4. Para seleccionar el directorio local en el que quieres clonar el repositorio, junto al campo "Ruta de acceso local", haz clic en Elegir... y ve al directorio.
5. En la parte inferior de la ventana "Clonar un repositorio", haz clic en Clonar.
6. Lee la información en la ventana "¿Cómo planeas usar esta bifurcación?" .

    + Si planea usar esta bifurcación para contribuir con el repositorio ascendente original, haga clic en To contribute to the parent project (Para contribuir con el proyecto).
    + Si planea usar esta bifurcación para un proyecto que no esta conectado al elemento ascendente, haga clic en For my own purposes (Para mis propios propósitos).  


7. Haga clic en Continuar.
