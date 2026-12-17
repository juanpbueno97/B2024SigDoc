#Markdown

------------------------------

##Que es Markdown
Markdown es un lenguaje de marcado ligero.  Es un lenguaje de marcado sin formato que se utiliza para crear documentos legibles tanto en su forma original como en su forma convertida. Markdown es fácil de aprender y utilizar, y es compatible con una amplia gama de aplicaciones.

Markdown se utiliza para una variedad de propósitos, incluyendo:

- Creación de documentos, como blogs, sitios web, artículos, presentaciones, etc.
- Toma de notas
- Creación de documentación técnica
- Creación de código

--------------------

##Negrita y cursiva

Crear negritas y cursivas con Markdown es particularmente fácil, ya que solo son necesarios los asteriscos. Para poner una palabra o grupo de palabras en cursiva, inserta un asterisco antes y después de ellas. Para la negrita, utiliza dos. Si deseas remarcar un área de texto en negrita y cursiva, pon tres asteriscos. Como alternativa, también puedes utilizar guiones bajos.

*Texto en cursiva*
_Texto en cursiva_
**Texto en negrita**
__Texto en negrita__
***Texto en cursiva y negrita***
___Texto en cursiva y negrita___

```
*Texto en cursiva*
_Texto en cursiva_
**Texto en negrita**
__Texto en negrita__
***Texto en cursiva y negrita***
___Texto en cursiva y negrita___
```

--------------

##Título
```
# Título 1
## Título 2
### Título 3
#### Título 4
##### Título 5
###### Título 6
```

--------------------

##Párrafos

En el lenguaje Markdown, utilizamos líneas vacías para separar los párrafos. Para crear un bloque de texto completamente nuevo (etiqueta), simplemente se introduce una línea en blanco. Es importante tener en cuenta que para Markdown es suficiente si la línea está visualmente vacía. Por lo tanto, si contiene caracteres en blanco, como tabulaciones o espacios, el analizador los ignorará e interpretará que la línea está vacía. Si deseas insertar un salto de línea como el de la etiqueta
, introduce **dos espacios** al final de la línea.

-----------------

##Listas

Para crear una lista no ordenada en Markdown, puedes utilizar el signo de más, un guion o un asterisco. Con las tres opciones obtendrás el mismo resultado.

+ Elemento de la lista 1
+ Elemento de la lista 2
+ Elemento de la lista 3

```
 + Elemento de la lista 1
 + Elemento de la lista 2
 + Elemento de la lista 3
```

Si lo que quieres es crear una lista ordenada, deberás introducir un número con un punto directamente después.

1. Elemento de la lista 1
2. Elemento de la lista 2
3. Elemento de la lista 3

```
 1. Elemento de la lista 1
 2. Elemento de la lista 2
 3. Elemento de la lista 3
```

--------------

##Código

Para marcar un área de texto como código, Markdown utiliza el llamado acento grave, que no debe confundirse con la comilla simple. Se pone un acento al principio y otro al final del área de texto correspondiente para delimitarla. De esta manera, el código fuente o los comandos de software se pueden insertar directamente en el texto.

```
Así se escribe `código`.
```
`código`

Para marcar un bloque completo como código fuente, inserta una tabulación o cuatro espacios en blanco en cada línea. Si deseas sangrar más algunas líneas, solo tienes que añadir más tabulaciones o espacios.

`Aquí todavía continúa el texto.
  Esta es la primera línea del bloque de código.
     La segunda línea tiene aún más sangría.
  Esta es otra línea del bloque de código.
Aquí vuelve a empezar el texto.`

```
`Aquí todavía continúa el texto.
  Esta es la primera línea del bloque de código.
     La segunda línea tiene aún más sangría.
  Esta es otra línea del bloque de código.
Aquí vuelve a empezar el texto.`
```

Si eres de los que prefieren utilizar caracteres para iniciar y finalizar los bloques de código, también puedes marcar el área correspondiente insertando tres acentos graves al principio y al final. Asimismo, muchos editores de Markdown ofrecen la opción de resaltar el texto automáticamente con colores. Para hacerlo, justo después de los tres acentos graves, especifica el lenguaje del código fuente en que está escrito el texto.

```html
<html>
  <head>
  </head>
</html>
```

```
```<html>
    <head>
    </head>
</html>```
```



##Imágenes e hipervínculos

###Hypervinculo o Link

Con Markdown también puedes insertar imágenes e hipervínculos en tu texto. Ambos se introducen mediante una combinación de corchetes y paréntesis. Para crear un enlace, debes escribir el texto de anclaje –es decir, las palabras o frases que se verán en el texto– entre corchetes y añadir el URL directamente después entre paréntesis. Además, si deseas añadir al hipervínculo un título opcional que el usuario verá cuando desplace el ratón sobre él, solo tienes que escribir el texto entre paréntesis y entre comillas dobles, separado del URL por un espacio.

```
A continuación se muestra un [Link](https://ejemplo.com/ "Título opcional del enlace").
```

Si insertas un URL o una dirección de correo electrónico en el texto principal, la mayoría de los editores de Markdown crearán automáticamente un hipervínculo seleccionable. Para implementarlo, utiliza los caracteres de menor que y mayor que. Marcando el URL como código con los acentos graves, como es habitual, evitarás que el editor lo implemente automáticamente.

<https://ejemplo.com>
`https://ejemplo.com`

```
<https://ejemplo.com>
`https://ejemplo.com`
```

###Imagenes

Al igual que los hipervínculos, en los documentos Markdown también se pueden insertar imágenes. En este caso, primero tendrás que poner un signo de exclamación. Después, deberás escribir el texto alternativo de la imagen entre corchetes y el URL que dirige a la imagen entre paréntesis. Esta se mostrará directamente en el texto.

```
![Esta es una imagen de ejemplo](https://ejemplo.com/imagen.jpg)
```
![Esta es una imagen de ejemplo](https://ejemplo.com/imagen.jpg)

**Imagen con hypervinculo**

También es posible combinar imágenes e hipervínculos. Si deseas insertar un enlace en el que se pueda hacer clic detrás de la imagen, puedes anidar una función dentro de la otra. En este caso, la imagen se convertirá en un texto de anclaje y, por lo tanto, deberá figurar entre corchetes.

```
[![Esta es una imagen de ejemplo](https://ejemplo.com/imagen.jpg)](https://ejemplo.com)
```

------------

##Tablas

Markdown permite dibujar tablas mediante plecas (|). Cada celda está separada por uno de estos caracteres. Para crear encabezados que se distingan visualmente del resto del contenido, se subrayan las celdas correspondientes con guiones.

|Columna 1|Columna 2|
|---------|---------|
|    A    |    B    |
|    C    |    D    |

```
|Columna 1|Columna 2|
|---------|---------|
|    A    |    B    |
|    C    |    D    |
```

Lo cierto es que no importa si las plecas están una debajo de la otra: esto solo facilita la legibilidad cuando se ve el documento Markdown en su versión sin formato. Lo mismo se aplica a las plecas que aparecen a los lados, que también son irrelevantes en términos de compilación.

------------

##Enmascaramiento con barra invertida

Además de los caracteres específicos correspondientes a HTML, Markdown utiliza ciertos símbolos para el marcado. Si se utilizan, el analizador reaccionará cuando realice la conversión. Son los siguientes:

```

Asterisco: *
Guion: -
Guion bajo: _
Paréntesis: ()
Corchetes: []
Llaves: {}
Punto: .
Signo de exclamación: !
Almohadilla: #
Acento grave: `
Barra invertida: \

```

Para utilizar estos caracteres en sentido literal, solo debes insertar una barra invertida delante de cada uno de ellos. Es importante escribir la barra invertida antes de cada carácter, por ejemplo, tanto delante del paréntesis de apertura como del de cierre.

Esto es un \*ejemplo con asteriscos\*

```
Esto es un \*ejemplo con asteriscos\*.
```

