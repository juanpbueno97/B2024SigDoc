# Instalación de Ubuntu SErver 22.04.2 LTS

Estos son los pasos a realizar para instalar en una máquina virtual Ubuntu Server 22.04.2 LTS, publicada el 23 de febrero de 2023.

Puede descargar la imagen .iso de instalación de la versión más reciente de **Ubuntu Server 22.04 LTS** de la página de descarga oficial ([https://releases.ubuntu.com/22.04/](https://releases.ubuntu.com/22.04/))

----------------------------

Entre corchetes se indica el tiempo que tarda en pasar al paso siguiente una vez elegida la opción correspondiente.  

Los cuadros con borde negro contienen las pulsaciones de teclado que se realizan en ese paso de la instalación, que se deben incluir en el constructor de packer de la máquina virtual. En los casos en que se desplaza el cursor en una pantalla, se han añadido unos segundos de espera antes de pulsar **Intro** para dar tiempo a ver que se realiza el movimiento del cursor en la pantalla.

-------------------------

## Instalación, paso a paso.

1. Inicia la intalación [50s]:

```
<enter><wait60>
```
![ubuntu server instalacion 1](./img/Ubuntu%20server/ubuntu-server-instalacion-01.png)

------------------


2. Elija el idioma español [1 s]:

```
<down><down><wait3><enter><wat2>
```
![ubuntu server instalacion 2](./img/Ubuntu%20server/ubuntu-server-instalacion-02.png)

![ubuntu server instalacion 2_2](./img/Ubuntu%20server/ubuntu-server-instalacion-02_2.png)

3. Conforme la disposicion del eclado elegida [1 s]:

```
<enter><wait2>
```
![ubuntu server instalacion 3](./img/Ubuntu%20server/ubuntu-server-instalacion-03.png)

4. Confirme el tipo de intalación [1 s]:

```
<enter><wait2>
```
![ubuntu server instalacion 4](./img/Ubuntu%20server/ubuntu-server-instalacion-04.png)

5. Confirme el interfaz de red [1 s]:

```
<enter><wait2>
```
![ubuntu server instalacion 5](./img/Ubuntu%20server/ubuntu-server-instalacion-05.png)

6. Confirme el proxy utilizando (en este caso, ningun)[1 s]:
```
<enter><wait2>
```
![ubuntu server instalacion 6](./img/Ubuntu%20server/ubuntu-server-instalacion-06.png)

7. Confirme la dirección del mirror [1 s]:
```
<enter><wait2>
```
![ubuntu server instalacion 7](./img/Ubuntu%20server/ubuntu-server-instalacion-07.png)

8. Confirme la configuración del disco como grupo LVM[1 s]:
```
<down><down><down><down><down><wait3><enter><wait2>
``` 
![ubuntu server instalacion 8](./img/Ubuntu%20server/ubuntu-server-instalacion-08.png)

![ubuntu server instalacion 8,2](./img/Ubuntu%20server/ubuntu-server-instalacion-08_2.png)

9. Confirme la configuración del disco [1 s]:
```
<enter><wait2>
```
![ubuntu server instalacion 9](./img/Ubuntu%20server/ubuntu-server-instalacion-09.png)

10. Confirme de nuevo la configuración del disco [1 s]:
```
<down><wait3><enter><wait2>
```
![ubuntu server instalacion 10](./img/Ubuntu%20server/ubuntu-server-instalacion-10.png)
![ubuntu server instalacion 10,2](./img/Ubuntu%20server/ubuntu-server-instalacion-10_2.png)

11. Escriba su nombre completo (en la captura, mclibre) [1 s]:
```
mclibre<enter><wait2>
```
![ubuntu server instalacion 11](./img/Ubuntu%20server/ubuntu-server-instalacion-11.png)
![ubuntu server instalacion 11,2](./img/Ubuntu%20server/ubuntu-server-instalacion-11_2.png)

12. Escriba el nombre de la máquina (en la captura, ubuntu)[1 s]
```
ubuntu<enter><wait2>
```
![ubuntu server instalacion 12](./img/Ubuntu%20server/ubuntu-server-instalacion-12.png)

13. Escriba su nombre de usuario (en la captura, mclibre) [1 s]:.3
```
mclibre<enter><wait2>
```
![ubuntu server instalacion 13](./img/Ubuntu%20server/ubuntu-server-instalacion-13.png)

14. Escriba su contraseña de usuario (en la captura, mclibre) [1 s]:
```
mclibre<enter><wait2>
```
![ubuntu server instalacion 14](./img/Ubuntu%20server/ubuntu-server-instalacion-14.png)

15. Repita su contraseña de usuario (en la captura, mclibre) [1 s]:
```
mclibre<enter><wait2>
```
![ubuntu server instalacion 15](./img/Ubuntu%20server/ubuntu-server-instalacion-15.png)

16. Confirme los datos del usuario [1 s]:
```
<enter><wait2>
```
![ubuntu server instalacion 16](./img/Ubuntu%20server/ubuntu-server-instalacion-16.png)

17. En esta instalación no necesitamos actualizarnos a Ubuntu Pro [1 s]:
```
<enter><wait2>
```
![ubuntu server instalacion 17](./img/Ubuntu%20server/ubuntu-server-instalacion-17.png)

18. Instale el servidor OpenSSH [1 s]:
```
<spacebar><down><down><wait3><enter><wait3>
```
![ubuntu server instalacion 18](./img/Ubuntu%20server/ubuntu-server-instalacion-18.png)
