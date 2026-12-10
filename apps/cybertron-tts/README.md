# Cybertron TTS — MVP 0.1

Primer prototipo funcional de texto a voz para validar el flujo de narración de Cybertron y Semillitas de la Biblia.

## Ejecutar
Abre `index.html` en un navegador moderno (Chrome o Edge recomendado). No requiere instalación, cuenta, clave API, servidor ni dependencias.

## Qué funciona
- Texto de hasta 12.000 caracteres.
- Detección de voces instaladas/disponibles en el navegador.
- Prioriza voces en español.
- Reproducción, pausa, continuación y detención.
- Ajustes de velocidad, tono y volumen.
- Funciona en el dispositivo mediante la API Web Speech del navegador.

## Límites conocidos
- La voz y su calidad dependen del navegador, sistema operativo y paquetes de voz disponibles.
- El navegador o sistema operativo puede utilizar servicios de voz locales o remotos según su configuración.
- Esta versión reproduce voz, pero no exporta MP3/WAV.
- No incluye todavía un backend ni una API HTTP para OpenCode/agentes.
- No sustituye una voz infantil profesional; hay que escuchar las voces disponibles y validar su adecuación.

## Privacidad y coste
No se envía el texto a un servidor de Cybertron porque no existe backend en esta versión. El tratamiento concreto de la voz depende del motor del dispositivo/navegador. No hay servicios de pago integrados ni claves.

## Siguiente incremento técnico
Añadir un motor TTS autocontenido (por ejemplo Piper con un modelo español cuya licencia se verifique), una API HTTP local y exportación WAV; después evaluar alojamiento remoto gratuito y seguro. No se debe desplegar ni instalar nada automáticamente.
