# Procedimiento para conectar agentes a GitHub

Este documento es una guía. No se han concedido permisos externos ni compartido credenciales.

## Antes de conectar
1. Confirmar el nombre exacto de la aplicación y su editor oficial.
2. Revisar privacidad, retención, entrenamiento, subprocesadores y región.
3. Entrar a GitHub desde la página oficial de la aplicación; no entregar contraseñas ni tokens por chat.
4. Seleccionar únicamente los repositorios necesarios.
5. Comenzar con permisos de lectura. No autorizar administración, eliminación, Actions, secrets o escritura si no son indispensables.
6. No seleccionar desktop-tutorial privado en esta primera fase.
7. Registrar fecha, aplicación, repositorios seleccionados y permisos concedidos.

## Kimi Work, Claude Desktop, Codex, Antigravity y Goose
La disponibilidad de conectores GitHub depende de la versión y funciones de cada aplicación. Si no existe integración oficial, usar una copia local controlada del repositorio, sin secretos. No introducir un token personal en prompts ni archivos de configuración sin una guía oficial verificada.

## CodeRabbit
1. Abrir la página oficial de CodeRabbit y elegir la integración GitHub.
2. En la instalación de GitHub App, seleccionar repositorios específicos.
3. Empezar con repositorios de prueba o de bajo riesgo.
4. Configurar revisión de PR; desactivar auto-merge y automatizaciones que publiquen cambios.
5. Verificar los permisos solicitados antes de confirmar.

## Secretos y tokens
- Nunca pegar PAT, OAuth token, clave SSH privada, archivo .env, credenciales o secretos en una conversación.
- Preferir OAuth/GitHub App y alcance mínimo.
- No compartir una credencial entre agentes.
- Revocar la instalación o autorización desde GitHub si deja de utilizarse.
- No guardar credenciales en este repositorio.

## Validación
La conexión solo se considera completada cuando el usuario confirma la pantalla de autorización y una prueba de lectura limitada funciona. La mera aparición de un repositorio público en una búsqueda no demuestra que el agente tenga una conexión privada autorizada.