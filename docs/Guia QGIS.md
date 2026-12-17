# Guia QGIS

## Cargar WMS

Para cargar un WMS en QGis primero se debe tener copiado en portapapeles la dirección del WMS que se desea cargar. 
Un ejemplo de esto es accediendo a la página de la IDE ([https://www.gub.uy/infraestructura-datos-espaciales/geoservicios-ideuy](https://www.gub.uy/infraestructura-datos-espaciales/geoservicios-ideuy)) y copiar uno de los links disponibles. En este caso tomaremos el WMS de ortofotos para el documento ([https://mapas.ide.uy/geoservicios/WMS/WMS_Uruguay_IDEuy_Ortofotos](https://mapas.ide.uy/geoservicios/WMS/WMS_Uruguay_IDEuy_Ortofotos)).

1. En QGis dirigirse al **navegador** ubicado a la izquierda de la pantalla y bajar hasta **WMS/WMTS**.
2. Click derecho sobre **WMS/WMS** y **Conexión nueva…**.
3. En el ImputField Nombre ingresar el nombre con el que se verá en el **navegador**.
4. En el InputField URL se debe ingresar la URL del WMS, el que tomamos de la página de la IDE. Luego click en **Aceptar**.
5. Para utilizar el WMS agregado debemos buscar en el navegador el que deseemos incluir y arrastrarlo. A partir de ahí podremos habilitar o deshabilitar desde el apartado de **Capas**.

Otro modo de hacer este proceso es presionando **Ctrl + Shift + R** lo cual nos abrirá una ventana. En ella  vamos a WMS/WMTS y presionamos Nuevo. A partir de aquí se procede desde el punto 3 de igual manera.

## Producción de salida

En QGis, una vez terminado, para ir a producción y realizar el mapa debemos clickar el botón **Nueva composición de impresión** (Ctrl + P) en la Barra de Herramientas del Proyecto. 

Una vez clicado te solicitará un nombre para la composición.

Te abrirá una ventana de producción. Tendrás la caja de herramientas en el lateral izquierdo, y en la parte superior las herramientas de navegación y de composición. 
Aquí se podrá guardar el proyecto (foto del botón), hacer una nueva composición (foto del botón), duplicar la composición (foto del botón), administrar composiciones (foto del botón), abrir elementos de plantilla (foto del botón), guardar como plantilla (foto del botón), añadir páginas (foto del botón) y los botones propios de impresión entre los que están exportar como imagen (foto del botón), cono SVG (foto del botón) o como PDF (foto del botón).

Para agregar, un componente como puede ser la imagen del mapa o la barra de escala, hay dos formas. Una es utilizando los botones de la Caja de Herramientas y la otra con el menú desplegable **Añadir elemento**. 

## Crear shape y dibujar

### Creación de shape
Para crear un shape primero debemos dirigirnos al menú desplegable **Capa**, luego a **Crear capa** y **Nueva capa de archivo shape…**. Se desplegará una ventana en la que deberemos setear las opciones del shape. 
Primero escogemos el nombre y la ubicación. Para esto clickamos el botón de explorar (...), aquí buscamos la ubicación donde guardarlo y el nombre. Luego damos a Guardar.
Luego en **Tipo de geometría** seleccionamos el tipo de componente que deseamos ingresar en el shape, que puede ser punto, multipunto, línea, polígono o ningún tipo de geometría.
Para configurar la tabla puedes eliminar o agregar elementos. 
Para agregar debes agregar un nombre al campo, luego seleccionar el tipo de dato que se ingresará (texto, entero, decimal o fecha), la longitud y luego clickamos **Añadir a la lista de campos**.
Para eliminar elementos debemos seleccionar el elemento de la lista de campos y **Eliminar campo**.
Para finalizar el proceso clickamos **Aceptar**. Cabe destacar que para poder hacerlo debe haber cuanto menos un elemento en la lista de campos.

### Dibujar shape
Para dibujar en el shape debemos tenerlo seleccionado en capas. Luego en la barra Digitalización clickamos en el botón
**Conmutar Edición**.
Para agregar elementos a la capa seleccionada clickamos en **Añadir…** o presionamos **“Ctrl” + “.”** (punto). Se agregan los elementos clicando en los lugares correspondientes y para culminar se hace click derecho. Aquí se desplegará una ventana que pide completar los datos que incluiste para el shape.
Una vez terminada la edición se presiona **Guardar capa en edición** y se sale del modo editor presionando nuevamente en **Conmutar edición**.



