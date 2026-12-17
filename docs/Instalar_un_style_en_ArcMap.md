# Instalar un Style en ArcMap

![Banner Instalar un style en ArcMap](./img/Instalar_un_style_en_ArcMap/banner_Instalar_un_style_en_ArcMap.jpg)

## Introducción

Los archivos de estilo (`.style`) en **ArcMap** almacenan conjuntos personalizados de simbología, paletas de colores, norte cartográfico, barras de escala y elementos gráficos estandarizados. Esta guía detalla cómo cargar e incorporar un archivo `.style` externo dentro de tu entorno de trabajo.

---

## Requisitos previos

* Contar con el archivo de estilo con extensión **`.style`** guardado en una carpeta local o de red accesible.
* Tener **ArcMap** abierto con un proyecto nuevo o existente.

---

## Pasos para instalar el Style

1. **Abrir el Administrador de Estilos:**
   En la barra de menú superior de ArcMap, haz clic en **Customize** (Personalizar) y selecciona **Style Manager...** (Administrador de estilos).

2. **Acceder a la lista de estilos disponibles:**
   En la ventana del *Style Manager*, haz clic en el botón **Styles...** ubicado en el panel derecho.

3. **Agregar el archivo `.style` al sistema:**
   * En la ventana *Style References*, haz clic en el botón **Add Style to List...**.
   * Navega hasta la carpeta donde guardaste tu archivo `.style`, selecciónalo y haz clic en **Open** (Abrir).

4. **Verificar y confirmar la activación:**
   * Asegúrate de que la casilla junto al nombre del nuevo estilo quede marcada (✔) dentro de la lista *Style References*.
   * Haz clic en **OK** para cerrar las referencias y luego en **Close** para salir del *Style Manager*.

---

<video width="100%" controls preload="metadata">
  <source src="../img/Instalar_un_style_en_ArcMap/2-Instalar un style en ArcMap_H264.mp4" type="video/mp4">
  Tu navegador no soporta la reproducción de video.
</video>



---

## Verificación de uso

1. En la tabla de contenidos (*Table Of Contents*), haz clic sobre el símbolo de una capa vectorial para abrir el **Symbol Selector**.
2. Comprueba que los nuevos símbolos, colores o elementos del archivo `.style` cargado aparezcan disponibles en el listado para su aplicación inmediata.

> **Nota:** Si deseas que el estilo quede guardado de forma permanente como parte de tu plantilla predeterminada para futuros mapas, guarda los cambios en el documento o sobrescribe la plantilla `Normal.mxt`.