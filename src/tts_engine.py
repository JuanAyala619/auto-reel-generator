import asyncio
import edge_tts

async def generar_audio(texto: str, archivo_salida: str, voz: str = "es-MX-JorgeNeural") -> None:
    """Convierte un texto en un archivo de audio MP3 usando Edge TTS."""
    comunicador = edge_tts.Communicate(texto, voz)
    await comunicador.save(archivo_salida)
    print(f"Audio guardado exitosamente en: {archivo_salida}")

def texto_a_voz(texto: str, archivo_salida: str = "output/voz.mp3", voz: str = "es-MX-JorgeNeural") -> str:
    """Función síncrona envoltorio para ejecutar la generación de audio."""
    asyncio.run(generar_audio(texto, archivo_salida, voz))
    return archivo_salida
