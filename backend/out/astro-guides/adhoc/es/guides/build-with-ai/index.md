---
title: Creando sitios Astro con herramientas de IA | Docs
source_url: https://docs.astro.build/es/guides/build-with-ai
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.430469Z'
content_hash: 1e0a2a7bfcefadb5afd823ae121c8b559307c555d9ebf5d95e415fc3b9c9893a
breadcrumbs: []
parent: null
order: 13
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.430469+00:00'
---

# Creando sitios Astro con herramientas de IA <a id="_top"></a>

Los editores potenciados por IA y las herramientas de codificación con agentes generalmente tienen un buen conocimiento de las API y conceptos principales de Astro. Sin embargo, algunos pueden usar API más antiguas y no estar al tanto de las funciones más recientes o de los cambios recientes en el framework.
Esta guía cubre cómo mejorar las herramientas de IA con conocimiento actualizado de Astro y proporciona las mejores prácticas para crear sitios Astro con asistencia de IA.
## Servidor MCP de la documentación de Astro <a id="servidor-mcp-de-la-documentación-de-astro"></a>
[Sección titulada «Servidor MCP de la documentación de Astro»](#servidor-mcp-de-la-documentación-de-astro)

Puedes asegurarte de que tus herramientas de IA tengan conocimiento actualizado de Astro a través del servidor MCP (Model Context Protocol) de la documentación de Astro. Este proporciona acceso en tiempo real a la documentación más reciente, ayudando a las herramientas de IA a evitar recomendaciones desactualizadas y asegurando que comprendan las mejores prácticas actuales.
A diferencia de los modelos de IA entrenados con datos estáticos, el servidor MCP proporciona acceso a la documentación más reciente de Astro. El servidor es gratuito, de código abierto y se ejecuta de forma remota sin necesidad de instalar nada localmente.
El servidor MCP de la documentación de Astro utiliza la API de [kapa.ai](https://www.kapa.ai/) para mantener un índice actualizado de la documentación de Astro.
### Detalles del servidor <a id="detalles-del-servidor"></a>
[Sección titulada «Detalles del servidor»](#detalles-del-servidor)

- **Name**: Astro Docs
- **URL**: `https://mcp.docs.astro.build/mcp`
- **Transport**: HTTP transmitible

### Instalación <a id="instalación"></a>
[Sección titulada «Instalación»](#instalación)

El proceso de configuración varía según tu herramienta de desarrollo de IA. Es posible que algunas herramientas se refieran a los servidores MCP como conectores, adaptadores, extensiones o complementos.
#### Configuración manual <a id="configuración-manual"></a>
[Sección titulada «Configuración manual»](#configuración-manual)

Muchas herramientas admiten un formato de configuración JSON común para servidores MCP. Si no hay instrucciones específicas para la herramienta que elegiste, es posible que puedas agregar el servidor MCP de la documentación de Astro incluyendo la siguiente configuración en los ajustes MCP de tu herramienta:
- 
							[
								
								HTTP transmisible
							](#tab-panel-0-0)
						
- 
							[
								
								Proxy local
							](#tab-panel-0-1)
						

*Configuración de MCP*

```json
{  "mcpServers": {    "Astro docs": {      "type": "http",      "url": "https://mcp.docs.astro.build/mcp"    }  }}
```

*Configuración de MCP*

```json
{  "mcpServers": {    "Astro docs": {      "type": "stdio",      "command": "npx",      "args": ["-y", "mcp-remote", "https://mcp.docs.astro.build/mcp"]    }  }}
```

#### CLI de Claude Code <a id="cli-de-claude-code"></a>
[Sección titulada «CLI de Claude Code»](#cli-de-claude-code)

[Claude Code](https://docs.anthropic.com/es/docs/claude-code/overview) es una herramienta de codificación con agentes que se ejecuta en la línea de comandos. Habilitar el servidor MCP de la documentación de Astro le permite acceder a la documentación más reciente mientras genera código para Astro.
Instalar usando el comando de la terminal:
*Ventana de terminal*

```shell
claude mcp add --transport http astro-docs https://mcp.docs.astro.build/mcp
```

[Más información sobre el uso de servidores MCP con Claude Code](https://docs.anthropic.com/es/docs/claude-code/mcp)
#### GitHub Action de Claude Code <a id="github-action-de-claude-code"></a>
[Sección titulada «GitHub Action de Claude Code»](#github-action-de-claude-code)

Claude Code también ofrece una GitHub Action que se puede usar para ejecutar comandos en respuesta a eventos de GitHub. Habilitar el servidor MCP de la documentación de Astro le permite acceder a la documentación más reciente mientras responde preguntas en los comentarios o genera código para Astro.
Puedes configurarlo para usar el servidor MCP de la documentación de Astro para acceder a la documentación agregando lo siguiente al archivo de flujo de trabajo:
*.github/workflows/claude.yml*

```yaml
# ...resto de la configuración de tu flujo de trabajo- uses: anthropics/claude-code-action@beta  with:    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}    mcp_config: |      {        "mcpServers": {          "astro-docs": {            "type": "http",            "url": "https://mcp.docs.astro.build/mcp"          }        }      }    allowed_tools: "mcp__astro-docs__search_astro_docs"
```

[Más información sobre el uso de servidores MCP con la GitHub Action de Claude Code](https://github.com/anthropics/claude-code-action?tab=readme-ov-file#using-custom-mcp-configuration)
#### Codex CLI <a id="codex-cli"></a>
[Sección titulada «Codex CLI»](#codex-cli)

Codex CLI es una herramienta de codificación con IA en la línea de comandos que puede usar el servidor MCP de la documentación de Astro para acceder a la documentación mientras genera código para Astro.
Puedes configurar los servidores MCP a nivel global en el archivo `~/.codex/config.toml`, o en un archivo `.codex/config.toml` en la raíz de un proyecto.
*~/.codex/config.toml*

```toml
[mcp_servers.astro-docs]command = "npx"args = ["-y", "mcp-remote", "https://mcp.docs.astro.build/mcp"]
```

[Más información sobre el uso de servidores MCP con Codex CLI](https://developers.openai.com/codex/mcp)
#### Cursor <a id="cursor"></a>
[Sección titulada «Cursor»](#cursor)

[Cursor](https://cursor.com) es un editor de código con IA. Agregar el servidor MCP de la documentación de Astro permite que Cursor acceda a la documentación más reciente de Astro mientras realiza tareas de desarrollo.
Instala haciendo clic en el botón de abajo:
[
	
	Agregar a Cursor
	
](cursor://anysphere.cursor-deeplink/mcp/install?name=Astro%20docs&config=eyJ1cmwiOiJodHRwczovL21jcC5kb2NzLmFzdHJvLmJ1aWxkL21jcCJ9)
[Más información sobre el uso de servidores MCP con Cursor](https://docs.cursor.com/context/mcp)
#### Visual Studio Code <a id="visual-studio-code"></a>
[Sección titulada «Visual Studio Code»](#visual-studio-code)

[Visual Studio Code](https://code.visualstudio.com) admite servidores MCP cuando se usa Copilot Chat. Agregar el servidor MCP de la documentación de Astro permite que VS Code acceda a la documentación más reciente de Astro al responder preguntas o realizar tareas de codificación.
Instala haciendo clic en el botón de abajo:
[
	
	Agregar a VS Code
	
](vscode:mcp/install?%7B%22name%22%3A%22Astro%20docs%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.docs.astro.build%2Fmcp%22%7D)
[Más información sobre el uso de servidores MCP con VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers#_add-an-mcp-server)
#### Warp <a id="warp"></a>
[Sección titulada «Warp»](#warp)

[Warp](https://warp.dev) (anteriormente Warp Terminal) es un entorno de desarrollo de agentes creado para programar con múltiples agentes de IA. Agregar el servidor MCP de la documentación de Astro permite que Warp acceda a la documentación más reciente de Astro al responder preguntas o realizar tareas de codificación.
1. Abre la configuración de Warp y ve a IA \> Servidores MCP \> Administrar servidores MCP.
2. Haz clic en “Agregar”.
3. Ingresa la siguiente configuración. Opcionalmente puedes configurar el servidor MCP de Astro para que se active al iniciar usando la bandera `start_on_launch`:

*MCP Configuration*

```json
{  "mcpServers": {    "Astro docs": {      "command": "npx",      "args": ["-y", "mcp-remote", "https://mcp.docs.astro.build/mcp"],      "env": {},      "working_directory": null,      "start_on_launch": true    }  }}
```
4. Haz clic en “Guardar”.

[Más información sobre el uso de servidores MCP con Warp](https://docs.warp.dev/knowledge-and-collaboration/mcp)
#### Claude.ai / Claude Desktop <a id="claudeai--claude-desktop"></a>
[Sección titulada «Claude.ai / Claude Desktop»](#claudeai--claude-desktop)

[Claude.ai](https://claude.ai) es un asistente de IA de propósito general. Agregar el servidor MCP de la documentación de Astro le permite acceder a la documentación más reciente al responder preguntas sobre Astro o generar código para Astro.
1. Navega a la [configuración de conectores de Claude.ai](https://claude.ai/settings/connectors).
2. Haz clic en “Agregar conector personalizado”. Es posible que necesites desplazarte hacia abajo para encontrar esta opción.
3. Ingresa la URL del servidor: `https://mcp.docs.astro.build/mcp`.
4. Establece el nombre como “Astro docs”.

[Más información sobre el uso de servidores MCP con Claude.ai](https://support.anthropic.com/es/articles/10168395-configuracion-de-integraciones-de-claude)
#### Windsurf <a id="windsurf"></a>
[Sección titulada «Windsurf»](#windsurf)

[Windsurf](https://windsurf.com/) es una herramienta de codificación con agentes impulsada por IA, disponible como complemento para editores o como editor independiente. Puede usar el servidor MCP de la documentación de Astro para acceder a la documentación mientras realiza tareas de codificación.
Windsurf no admite HTTP transmisible, por lo que requiere una configuración de proxy local:
1. Abre `~/.codeium/windsurf/mcp_config.json` en tu editor.
2. Agrega la siguiente configuración a los ajustes MCP de Windsurf:

*Configuración MCP*

```json
{  "mcpServers": {    "Astro docs": {      "command": "npx",      "args": ["-y", "mcp-remote", "https://mcp.docs.astro.build/mcp"]    }  }}
```
3. Guarda la configuración y reinicia Windsurf.

[Más información sobre el uso de servidores MCP con Windsurf](https://docs.windsurf.com/windsurf/cascade/mcp#mcp-config-json)
#### CLI de Gemini <a id="cli-de-gemini"></a>
[Sección titulada «CLI de Gemini»](#cli-de-gemini)

Gemini CLI es una herramienta de codificación con IA en la línea de comandos que puede usar el servidor MCP de la documentación de Astro para acceder a la documentación mientras genera código para Astro.
Puedes configurar los servidores MCP a nivel global en el archivo `~/.gemini/settings.json`, o en un archivo `.gemini/settings.json` en la raíz de un proyecto.
*.gemini/settings.json*

```json
{  "mcpServers": {    "Astro docs": {      "httpUrl": "https://mcp.docs.astro.build/mcp",    }  }}
```

[Más información sobre el uso de servidores MCP con Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md)
#### Google Antigravity <a id="google-antigravity"></a>
[Sección titulada «Google Antigravity»](#google-antigravity)

[Google Antigravity](https://antigravity.google/) es una plataforma de desarrollo agéntico.
1. Abre `~/.gemini/antigravity/mcp_config.json` siguiendo la [guía de Conexión de Servidores MCP Personalizados](https://antigravity.google/docs/mcp#connecting-custom-mcp-servers).
2. Agrega la siguiente configuración a `mcp_config.json`:

*mcp\_config.json*

```json
{  "mcpServers": {    "astro-docs": {      "serverUrl": "https://mcp.docs.astro.build/mcp"    }  }}
```
3. Guarda el archivo y haz clic en “Refresh” en la pestaña “Manage MCPs”.

#### Zed <a id="zed"></a>
[Sección titulada «Zed»](#zed)

[Zed](https://zed.dev) admite servidores MCP cuando se utilizan sus capacidades de IA. Puede usar el servidor MCP de la documentación de Astro para acceder a la documentación mientras realiza tareas de codificación.
1. Abre `~/.config/zed/settings.json` en tu editor.
2. Agrega la siguiente configuración a los ajustes MCP de Zed:

*MCP Configuration*

```json
{   "context_servers": {     "Astro docs": {       "settings": {},       "enabled": true,       "url": "https://mcp.docs.astro.build/mcp"     }   }}
```
3. Guarda la configuración.

[Más información sobre el uso de servidores MCP con Zed](https://zed.dev/docs/ai/mcp)
#### ChatGPT <a id="chatgpt"></a>
[Sección titulada «ChatGPT»](#chatgpt)

Consulta la [documentación MCP de OpenAI](https://platform.openai.com/docs/mcp#test-and-connect-your-mcp-server) para obtener instrucciones específicas de configuración.
#### Raycast <a id="raycast"></a>
[Sección titulada «Raycast»](#raycast)

[Raycast](https://www.raycast.com/) puede conectarse a servidores MCP para mejorar sus capacidades de IA. Al añadir el servidor MCP de Astro Docs, Raycast puede acceder a la documentación más reciente de Astro mientras responde a las preguntas.
Instala haciendo clic en el botón de abajo:
[
	
	Agregar a Raycast
	
](raycast://mcp/install?%7B%22name%22%3A%22Astro%20docs%22%2C%22type%22%3A%22stdio%22%2C%22command%22%3A%22npx%22%2C%22args%22%3A%5B%22-y%22%2C%20%22mcp-remote%22%2C%20%22https%3A%2F%2Fmcp.docs.astro.build%2Fmcp%22%5D%7D)
[Más información sobre el uso de servidores MCP con Raycast](https://manual.raycast.com/ai/model-context-protocol)
#### Opencode AI <a id="opencode-ai"></a>
[Sección titulada «Opencode AI»](#opencode-ai)

[Opencode AI](https://opencode.ai/) es una herramienta de codificación con IA de código abierto y basada en terminal que puede usar el servidor MCP de la documentación de Astro para acceder a la documentación mientras genera código para Astro.
Puedes configurar los servidores MCP en tu archivo de configuración de Opencode, normalmente llamado `opencode.json`, ubicado en la raíz de tu proyecto o en tu directorio de configuración global (por ejemplo, `~/.config/opencode/opencode.json`).
*Configuración MCP*

```json
{  "$schema": "https://opencode.ai/config.json",  "mcp": {    "Astro docs": {      "type": "remote",      "url": "https://mcp.docs.astro.build/mcp",      "enabled": true    }  }}
```

[Más información sobre el uso de Opencode AI](https://opencode.ai/)
#### GitHub Copilot Coding Agent <a id="github-copilot-coding-agent"></a>
[Sección titulada «GitHub Copilot Coding Agent»](#github-copilot-coding-agent)

[GitHub Copilot](https://docs.github.com/es/copilot/concepts/agents/coding-agent/about-coding-agent) puede usarse como agente de codificación impulsado por GitHub Actions. Habilitar el servidor MCP de la documentación de Astro le permite acceder a la documentación más reciente de Astro al responder preguntas o realizar tareas de codificación.
Puedes configurarlo para usar el servidor MCP de la documentación de Astro para acceder a la documentación agregando lo siguiente a la configuración del agente de codificación de Copilot en tu repositorio, disponible en `https://github.com/<tu-org>/<tu-repo>/settings/copilot/coding_agent`:
*Configuración MCP*

```json
{  "mcpServers": {    "astro-docs": {      "type": "http",      "url": "https://mcp.docs.astro.build/mcp",      "tools": ["mcp__astro-docs__search_astro_docs"]    }  }}
```

Aprende más sobre [extender el agente de codificación de GitHub Copilot con servidores MCP](https://docs.github.com/es/copilot/how-tos/use-copilot-agents/coding-agent/extend-coding-agent-with-mcp).
### Uso <a id="uso"></a>
[Sección titulada «Uso»](#uso)

Una vez configurado, puedes hacer preguntas sobre Astro a tu herramienta de IA, y esta recuperará información directamente de la documentación más reciente. Los agentes de codificación podrán consultar la documentación actualizada al realizar tareas de programación, y los chatbots podrán responder con precisión preguntas sobre las funciones, API y mejores prácticas de Astro.
### Solución de problemas <a id="solución-de-problemas"></a>
[Sección titulada «Solución de problemas»](#solución-de-problemas)

Si encuentras problemas:
- Verifica que tu herramienta admita transporte HTTP transmisible.
- Comprueba que la URL del servidor sea correcta: `https://mcp.docs.astro.build/mcp`.
- Asegúrate de que tu herramienta tenga acceso a internet.
- Consulta la documentación de integración MCP específica de tu herramienta.

Si aún tienes problemas, abre un issue en el [repositorio del servidor MCP de la documentación de Astro](https://github.com/withastro/docs-mcp/issues).
## Soporte de IA en Discord <a id="soporte-de-ia-en-discord"></a>
[Sección titulada «Soporte de IA en Discord»](#soporte-de-ia-en-discord)

La misma tecnología que impulsa el servidor MCP de Astro también está disponible como chatbot en el [Discord de Astro](https://astro.build/chat) para soporte autoservicio. Visita el canal `#support-ai` para hacer preguntas sobre Astro o el código de tu proyecto en lenguaje natural. Tu conversación se organiza automáticamente en hilos, y puedes hacer un número ilimitado de preguntas de seguimiento.
**Las conversaciones con el chatbot son públicas y están sujetas a las mismas reglas del servidor sobre lenguaje y comportamiento que el resto de nuestros canales**, pero no son revisadas activamente por nuestros miembros voluntarios de soporte. Para recibir ayuda de la comunidad, crea un hilo en nuestro canal regular `#support`.
## Modo en segundo plano <a id="modo-en-segundo-plano"></a>
[Sección titulada «Modo en segundo plano»](#modo-en-segundo-plano)


	**Agregado en:**
	`astro@7.0.0`
Cuando se detecta un agente de programación de IA en macOS y Linux, `` astro dev `` y a partir de la v7.2.0, `` astro preview `` inician automáticamente el servidor como un proceso en segundo plano independiente. Esto evita que el servidor bloquee la terminal del agente y le permite seguir trabajando mientras el servidor está en ejecución.
En Windows, o sin un agente de programación de IA, el servidor se inicia en primer plano y muestra los registros en la terminal. Aún puedes habilitar esta opción de forma explícita pasando la [flag `--background`](/es/reference/cli-reference/#--background).
Al iniciar el servidor, se escribe un archivo de bloqueo (`.astro/dev.json` o `.astro/preview.json`) que registra la URL, el puerto y el PID del servidor. Esto evita que se inicien servidores duplicados para un mismo proyecto.
Para desactivar el modo automático en segundo plano, establece la variable de entorno `ASTRO_DEV_BACKGROUND` o `ASTRO_PREVIEW_BACKGROUND` antes de ejecutar el comando:
*Ventana de terminal*

```shell
ASTRO_DEV_BACKGROUND=0 astro devASTRO_PREVIEW_BACKGROUND=0 astro preview
```
Consulta la referencia de la CLI para ver la lista completa de opciones y subcomandos de [`` astro dev ``](/es/reference/cli-reference/#astro-dev) y [`` astro preview ``](/es/reference/cli-reference/#astro-preview).

### Health endpoint <a id="health-endpoint"></a>
[Sección titulada «Health endpoint»](#health-endpoint)

El servidor de desarrollo expone un endpoint `/_astro/status` que devuelve `` {"ok": true} `` como JSON. Esto permite a los agentes y a otras herramientas comprobar de forma programática si el servidor de desarrollo está listo para aceptar peticiones. Este endpoint solo está disponible en el servidor de desarrollo y no existe en las compilaciones de producción.
## Consejos para el desarrollo de Astro potenciado por IA <a id="consejos-para-el-desarrollo-de-astro-potenciado-por-ia"></a>
[Sección titulada «Consejos para el desarrollo de Astro potenciado por IA»](#consejos-para-el-desarrollo-de-astro-potenciado-por-ia)

- **Comienza con plantillas**: En lugar de construir desde cero, pide a las herramientas de IA que comiencen con una [plantilla de Astro](https://astro.build/themes/) existente o usa `` npm create astro@latest `` con una opción de plantilla.
- **Usa `` astro add `` para integraciones**: Pide a las herramientas de IA que utilicen `` astro add `` para integraciones oficiales (por ejemplo, `` astro add tailwind ``, `` astro add react ``). Para otros paquetes, instálalos usando el comando de tu gestor de paquetes preferido en lugar de editar directamente `package.json`.

- **Verifica las APIs actuales**: Las herramientas de IA pueden usar patrones desactualizados. Pídeles que consulten la documentación más reciente, especialmente para funciones nuevas como sesiones y actions. Esto también es importante para funciones que han tenido cambios significativos desde su lanzamiento inicial, como las colecciones de contenido, o funciones que antes eran experimentales y que ahora pueden haber dejado de serlo.
- **Usa reglas de proyecto**: Si tu herramienta de IA lo permite, configura reglas de proyecto para aplicar las mejores prácticas y estándares de codificación, como los mencionados anteriormente.
Learn
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)