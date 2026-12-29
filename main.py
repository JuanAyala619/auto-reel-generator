from src.tts_engine import texto_a_voz

if __name__ == "__main__":
    guion_prueba = (
        "¿Sabías que puedes automatizar la creación de videos usando únicamente Python? "
        "Este audio fue generado desde cero como parte de un pipeline de inteligencia artificial."
    )
    texto_a_voz(guion_prueba)
