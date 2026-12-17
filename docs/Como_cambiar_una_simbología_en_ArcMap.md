# Guía para cambiar la simbología en ArcMap

![Banner Como_cambiar_una_simbología_en_ArcMap](.img\Como_cambiar_una_simbología_en_ArcMap\banner_Como_cambiar_una_simbologia_en_ArcMap.jpg)

Cambiar la simbología en **ArcMap** permite ajustar cómo se visualizan las capas vectoriales o ráster según su tipo de geometría o los atributos de su tabla.

---
<video width="100%" controls preload="metadata">
  <source src="../img/Como_cambiar_una_simbología_en_ArcMap/3-Como cambiar una simbología en ArcMap_H264.mp4" type="video/mp4">
  Tu navegador no soporta la reproducción de video.
</video>

---
## 1. Abrir las propiedades de simbología

1. En la **Tabla de contenido** (*Table Of Contents*), haz **clic derecho** sobre la capa que deseas modificar.
2. Selecciona **Properties...** (Propiedades).
3. Ve a la pestaña **Symbology**.

---

## 2. Elegir el método de representación

En el panel izquierdo de **Show:** verás distintas opciones según el tipo de capa:

* **Features > Single symbol:** aplica un único símbolo a todos los elementos de la capa (ideal para capas de referencia o límites generales).
* **Categories > Unique values:** asigna distintos colores o símbolos según el valor de un campo de texto o categoría (por ejemplo, tipo de uso de suelo o estado).
* **Quantities > Graduated colors:** clasifica valores numéricos en rangos de color (útil para densidad, población o porcentajes).
* **Quantities > Graduated symbols:** varía el tamaño del símbolo según el valor numérico de un campo.
* **Multiple attributes:** combina más de un campo para definir color, tamaño o rotación.

---

## 3. Personalizar un símbolo individual

1. Haz **clic sobre el símbolo** (cuadro de color, línea o punto) que quieres editar en la ventana de simbología para abrir el **Symbol Selector**.
2. Elige una plantilla de la lista o ajusta directamente:
   * **Color:** tono de relleno, contorno o trazo.
   * **Size / Width:** grosor en puntos (`pt`) para puntos, líneas o bordes de polígono.
   * **Angle:** rotación del símbolo si aplica.
3. Si necesitas un control más fino, haz clic en **Edit Symbol...** para modificar capas internas del símbolo (como relleno de patrón, líneas dobles o marcas personalizadas).
4. Haz clic en **OK** para cerrar el selector de símbolos.

---

## 4. Configurar categorías o rangos (si aplica)

* **En Unique values:**
  1. Selecciona el campo en **Value Field**.
  2. Haz clic en **Add All Values** (o **Add Value...** para agregar solo algunos).
  3. Desmarca los valores que no quieras mostrar y ajusta el **Color Ramp** si deseas cambiar la paleta completa.
* **En Graduated colors / symbols:**
  1. Elige el campo numérico en **Value**.
  2. Define el número de **Classes** y el método de clasificación en **Classify...** (por ejemplo, *Natural Breaks (Jenks)*, *Equal Interval* o *Quantile*).
  3. Ajusta la rampa de color o el rango de tamaños según convenga.

---

## 5. Aplicar y guardar el estilo

1. Haz clic en **Apply** para previsualizar el cambio en el mapa sin cerrar la ventana, o en **OK** para aplicar y cerrar.
2. *(Opcional)* Si quieres reutilizar esta simbología en otros mapas o proyectos:
   * Guarda un archivo de capa (`.lyr`): clic derecho sobre la capa en la Tabla de contenido > **Save As Layer File...**.
   * O guarda el símbolo en tu estilo personal: dentro del **Symbol Selector**, haz clic en **Save As...** para enviarlo a tu estilo de usuario.