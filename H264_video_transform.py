from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def obtener_duracion_segundos(ruta_video: Path) -> float:
    """Obtiene la duración total del video en segundos usando ffprobe."""
    if not shutil.which("ffprobe"):
        return 0.0

    comando = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(ruta_video),
    ]
    try:
        resultado = subprocess.run(
            comando, capture_output=True, text=True, check=True
        )
        return float(resultado.stdout.strip())
    except Exception:
        return 0.0


def dibujar_barra(
    porcentaje: float, tiempo_proc: float, velocidad: str, ancho: int = 30
):
    """Imprime la barra de progreso, segundos procesados y velocidad (ej. 3.2x)."""
    porcentaje = min(max(porcentaje, 0.0), 100.0)
    llenos = int(ancho * porcentaje / 100)
    barra = "█" * llenos + "░" * (ancho - llenos)
    sys.stdout.write(
        f"\r   [{barra}] {porcentaje:5.1f}% | {tiempo_proc:5.1f}s procesados | Vel: {velocidad:<6}"
    )
    sys.stdout.flush()


def generar_txt_referencia(ruta_video_convertido: Path) -> Path:
    """Crea un .txt junto al video convertido con el bloque HTML listo para pegar en MkDocs."""
    carpeta_guia = ruta_video_convertido.parent.name
    nombre_video = ruta_video_convertido.name
    ruta_relativa = f"../img/{carpeta_guia}/{nombre_video}"

    html_video = (
        '<video width="100%" controls preload="metadata">\n'
        f'  <source src="{ruta_relativa}" type="video/mp4">\n'
        "  Tu navegador no soporta la reproducción de video.\n"
        "</video>\n"
    )

    archivo_txt = ruta_video_convertido.with_suffix(".txt")
    archivo_txt.write_text(html_video, encoding="utf-8")
    return archivo_txt


def comprimir_video_web(ruta_video: str | Path, crf: int = 23) -> Path | None:
    """Comprime un video a MP4 (H.264 + AAC) sin bloqueos de buffer y con progreso real."""
    if not shutil.which("ffmpeg"):
        print(
            "❌ Error: 'ffmpeg' no está instalado o no está en el PATH de Windows."
        )
        return None

    entrada = Path(ruta_video).resolve()
    if not entrada.is_file():
        print(f"❌ Error: No se encontró el archivo '{entrada}'.")
        return None

    salida = entrada.parent / f"{entrada.stem}_H264.mp4"
    duracion_total = obtener_duracion_segundos(entrada)

    comando = [
        "ffmpeg",
        "-y",
        "-i",
        str(entrada),
        "-c:v",
        "libx264",
        "-preset",
        "fast",  # Más rápido manteniendo excelente calidad
        "-crf",
        str(crf),
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        "-progress",
        "pipe:1",
        "-nostats",
        str(salida),
    ]

    print(f"\n🎬 Procesando: {entrada.name}")
    if duracion_total > 0:
        print(f"   ⏱️ Duración detectada: {duracion_total:.1f} segundos")
    else:
        print(
            "   ⚠️ No se detectó la duración total; se mostrará el tiempo procesado."
        )

    # Usar archivo temporal para stderr evita que el PIPE se llene y congele FFmpeg
    with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as log_errores:
        proceso = subprocess.Popen(
            comando,
            stdout=subprocess.PIPE,
            stderr=log_errores,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )

        segundos_actuales = 0.0
        velocidad = "..."

        if proceso.stdout:
            for linea in proceso.stdout:
                linea = linea.strip()

                if linea.startswith("speed="):
                    velocidad = linea.split("=")[1].strip()

                elif linea.startswith("out_time_us="):
                    valor = linea.split("=")[1].strip()
                    if valor.isdigit():
                        segundos_actuales = int(valor) / 1_000_000
                        if duracion_total > 0:
                            porcentaje = (
                                segundos_actuales / duracion_total
                            ) * 100
                            dibujar_barra(
                                porcentaje, segundos_actuales, velocidad
                            )
                        else:
                            sys.stdout.write(
                                f"\r   ⏳ Procesados: {segundos_actuales:5.1f}s | Vel: {velocidad:<6}"
                            )
                            sys.stdout.flush()

                elif linea == "progress=end":
                    if duracion_total > 0:
                        dibujar_barra(100.0, duracion_total, velocidad)

        proceso.wait()
        print()

        if proceso.returncode != 0:
            log_errores.seek(0)
            print(f"❌ Falló la compresión con FFmpeg:\n{log_errores.read()}")
            return None

    # Generar el archivo .txt con la etiqueta <video> referenciada
    archivo_txt = generar_txt_referencia(salida)

    peso_inicial = entrada.stat().st_size / (1024 * 1024)
    peso_final = salida.stat().st_size / (1024 * 1024)
    ahorro = (
        ((peso_inicial - peso_final) / peso_inicial) * 100
        if peso_inicial > 0
        else 0
    )

    print("✅ ¡Compresión completada!")
    print(f"   📄 Video guardado : {salida}")
    print(f"   📝 Cita HTML (.txt): {archivo_txt}")
    print(
        f"   📉 Peso           : {peso_inicial:.2f} MB  ➜  {peso_final:.2f} MB (-{ahorro:.1f}%)"
    )

    return salida


if __name__ == "__main__":
    ejecucion_manual = len(sys.argv) <= 1

    if not ejecucion_manual:
        ruta_arg = sys.argv[1]
    else:
        ruta_arg = (
            input("Arrastra el video aquí y presiona Enter: ")
            .strip()
            .strip('"')
            .strip("'")
        )

    comprimir_video_web(ruta_arg)

    if ejecucion_manual:
        input("\nPresiona Enter para salir...")