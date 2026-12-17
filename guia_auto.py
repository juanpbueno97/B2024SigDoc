from pathlib import Path
import re
import shutil


def crear_guia():
    """Crea el .md, la carpeta en img/ y agrega la entrada en mkdocs.yml."""
    ruta_input = (
        input("\nIngresa la ruta de la carpeta raíz del proyecto (SigDocs): ")
        .strip()
        .strip('"')
        .strip("'")
    )
    ruta_proyecto = Path(ruta_input)

    if not ruta_proyecto.is_dir():
        print(f"❌ Error: La ruta '{ruta_proyecto}' no existe o no es una carpeta.")
        return

    ruta_docs = ruta_proyecto / "docs"
    ruta_img = ruta_docs / "img"
    ruta_yml = ruta_proyecto / "mkdocs.yml"

    if not ruta_docs.is_dir() or not ruta_yml.is_file():
        print(
            "❌ Error: No se encontró la carpeta 'docs' o el archivo 'mkdocs.yml' en esa ruta."
        )
        return

    entrada_nombre = input(
        "Ingresa el nombre de la nueva guía (ej. Instalar PostGIS): "
    ).strip()
    if not entrada_nombre:
        print("❌ Error: El nombre de la guía no puede estar vacío.")
        return

    # Garantiza que el título visible NUNCA tenga guiones bajos ni espacios dobles
    nombre_guia = re.sub(r"[_\s]+", " ", entrada_nombre).strip()
    # Genera el slug CON guiones bajos para el archivo .md y la carpeta en img/
    nombre_slug = nombre_guia.replace(" ", "_")

    archivo_md = ruta_docs / f"{nombre_slug}.md"
    carpeta_img = ruta_img / nombre_slug

    # 1. Crear archivo .md
    if archivo_md.exists():
        print(f"⚠️ El archivo '{archivo_md.name}' ya existe en 'docs/'.")
    else:
        contenido_inicial = (
            f"# {nombre_guia}\n\n"
            f"## Introducción\n\n"
            f"Describe aquí el objetivo de la guía.\n\n"
            f"## Pasos\n\n"
            f"1. Primer paso.\n"
        )
        archivo_md.write_text(contenido_inicial, encoding="utf-8")
        print(f"✅ Archivo creado: {archivo_md}")

    # 2. Crear carpeta en docs/img/
    carpeta_img.mkdir(parents=True, exist_ok=True)
    print(f"✅ Carpeta de imágenes lista: {carpeta_img}")

    # 3. Actualizar mkdocs.yml al final del apartado #-Guias:
    lineas = ruta_yml.read_text(encoding="utf-8").splitlines(keepends=True)
    indice_inicio = None

    for i, linea in enumerate(lineas):
        if re.match(r"^\s*#\s*-\s*Guias\s*:", linea, re.IGNORECASE):
            indice_inicio = i
            break

    if indice_inicio is None:
        print(
            "⚠️ No se encontró el apartado '#-Guias:' en 'mkdocs.yml'. Agrega la entrada manualmente:"
        )
        print(f"- {nombre_guia}: {nombre_slug}.md")
        return

    indice_insercion = indice_inicio + 1
    indentacion_item = ""

    for j in range(indice_inicio + 1, len(lineas)):
        linea_actual = lineas[j]
        linea_limpia = linea_actual.strip()

        if not linea_limpia:
            continue
        if linea_limpia.startswith("#"):
            break
        if linea_limpia.startswith("- "):
            indentacion_item = linea_actual[
                : len(linea_actual) - len(linea_actual.lstrip(" "))
            ]
            indice_insercion = j + 1

    nueva_linea = f"{indentacion_item}- {nombre_guia}: {nombre_slug}.md\n"

    if any(f"{nombre_slug}.md" in l for l in lineas):
        print(f"⚠️ '{nombre_slug}.md' ya está registrado en 'mkdocs.yml'.")
    else:
        if (
            indice_insercion > 0
            and not lineas[indice_insercion - 1].endswith("\n")
        ):
            lineas[indice_insercion - 1] += "\n"

        lineas.insert(indice_insercion, nueva_linea)
        ruta_yml.write_text("".join(lineas), encoding="utf-8")
        print(f"✅ Entrada agregada a 'mkdocs.yml': {nueva_linea.strip()}")


def borrar_guia():
    """Recibe la ruta del .md, borra el archivo, su carpeta en docs/img y su entrada en mkdocs.yml."""
    ruta_md_input = (
        input("\nArrastra o ingresa la ruta del archivo .md a borrar: ")
        .strip()
        .strip('"')
        .strip("'")
    )
    archivo_md = Path(ruta_md_input).resolve()

    if not archivo_md.is_file() or archivo_md.suffix.lower() != ".md":
        print(f"❌ Error: '{archivo_md}' no es un archivo .md válido o no existe.")
        return

    # Deduce docs/ y la carpeta raíz SigDocs a partir de la ubicación del archivo .md
    ruta_docs = archivo_md.parent
    ruta_proyecto = ruta_docs.parent
    ruta_img = ruta_docs / "img"
    ruta_yml = ruta_proyecto / "mkdocs.yml"

    if ruta_docs.name.lower() != "docs" or not ruta_yml.is_file():
        print(
            "❌ Error: El archivo .md debe estar dentro de la carpeta 'docs' junto a 'mkdocs.yml'."
        )
        return

    nombre_archivo = archivo_md.name
    carpeta_img = ruta_img / archivo_md.stem

    print(f"\n⚠️ Se eliminará permanentemente:")
    print(f"   - Archivo Markdown    : {archivo_md}")
    print(f"   - Carpeta de imágenes : {carpeta_img}")
    print(f"   - Entrada en          : {ruta_yml} (apartado #-Guias:)")

    confirmar = input("\n¿Confirmas el borrado? (s/n): ").strip().lower()
    if confirmar != "s":
        print("Operación cancelada.")
        return

    # 1. Borrar entrada dentro del apartado #-Guias: en mkdocs.yml
    lineas = ruta_yml.read_text(encoding="utf-8").splitlines(keepends=True)
    indice_inicio = None

    for i, linea in enumerate(lineas):
        if re.match(r"^\s*#\s*-\s*Guias\s*:", linea, re.IGNORECASE):
            indice_inicio = i
            break

    indice_a_borrar = None
    if indice_inicio is not None:
        for j in range(indice_inicio + 1, len(lineas)):
            linea_limpia = lineas[j].strip()
            if not linea_limpia:
                continue
            if linea_limpia.startswith("#"):
                break
            # Coincidencia exacta con ": Nombre_Archivo.md" al final de la línea
            if re.search(rf":\s*{re.escape(nombre_archivo)}\s*$", linea_limpia):
                indice_a_borrar = j
                break

    if indice_a_borrar is not None:
        linea_eliminada = lineas.pop(indice_a_borrar).strip()
        ruta_yml.write_text("".join(lineas), encoding="utf-8")
        print(f"✅ Entrada eliminada de 'mkdocs.yml': {linea_eliminada}")
    else:
        print(
            f"⚠️ No se encontró '{nombre_archivo}' dentro del apartado '#-Guias:' en 'mkdocs.yml'."
        )

    # 2. Borrar carpeta en docs/img/<mismo_nombre>
    if carpeta_img.exists() and carpeta_img.is_dir():
        shutil.rmtree(carpeta_img)
        print(f"✅ Carpeta eliminada: {carpeta_img}")
    else:
        print(f"ℹ️ No existía la carpeta '{carpeta_img.name}' en 'docs/img/'.")

    # 3. Borrar archivo .md
    archivo_md.unlink()
    print(f"✅ Archivo eliminado: {archivo_md}")


def main():
    print("=== Gestor de Guías SigDocs ===")
    print("1. Crear nueva guía")
    print("2. Borrar guía existente (pasando ruta del .md)")
    opcion = input("\nElige una opción (1 o 2): ").strip()

    if opcion == "1":
        crear_guia()
    elif opcion == "2":
        borrar_guia()
    else:
        print("❌ Opción no válida.")


if __name__ == "__main__":
    main()
    input("\nPresiona Enter para salir...")