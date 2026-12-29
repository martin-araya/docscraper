# Guía de Instalación Regular y Manejo de Certificados Multi-SO

Esta guía detalla cómo instalar `docscraper` como un comando nativo del sistema en cualquier sistema operativo (**macOS, Windows, Linux**) para su uso diario y regular, además de documentar la gestión de certificados SSL/TLS y compatibilidad con redes corporativas.

---

## 1. Instalación Rápida (Recomendada)

`docscraper` se distribuye como una herramienta de línea de comandos CLI moderna y empaquetada. La instalación recomendada es a través de **`uv tool`** (o alternativamente **`pipx`**), lo que garantiza:
- **Aislamiento total:** No contamina el Python del sistema ni requiere permisos de administrador (`sudo`).
- **Disponibilidad global:** El comando `docscraper` queda disponible en cualquier terminal (`$PATH`).
- **Sin problemas de certificados de firma del SO:** Al ejecutarse como entorno Python gestionado, **no** requiere certificados de firma de código de Apple Developer ($99/año) ni Microsoft Authenticode ($300+/año) que suelen bloquear ejecutables binarios `.exe` o `.app` con alertas de seguridad (SmartScreen / Gatekeeper).

### En macOS y Linux (Bash / Zsh)

Ejecuta el instalador automático:
```bash
# Desde la carpeta del proyecto
./scripts/install.sh
```

O manualmente con `uv`:
```bash
# 1. Instalar uv si aún no lo tienes:
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Instalar docscraper globalmente:
uv tool install /ruta/a/docscraper/backend
```

### En Windows (PowerShell)

Ejecuta en PowerShell:
```powershell
# Desde la carpeta del proyecto
.\scripts\install.ps1
```

O manualmente:
```powershell
# 1. Instalar uv si aún no lo tienes:
irm https://astral.sh/uv/install.ps1 | iex

# 2. Instalar docscraper:
uv tool install C:\ruta\a\docscraper\backend
```

### Con Homebrew (macOS y Linux)

```bash
brew tap martin-araya/docscraper https://github.com/martin-araya/docscraper.git
brew trust --formula martin-araya/docscraper/docscraper   # Homebrew 7 o posterior
brew install docscraper
docscraper init
```

La fórmula (`Formula/docscraper.rb`) instala las versiones exactas de `uv.lock`
en un entorno propio. `brew install --HEAD docscraper` instala lo último de la
rama `dev`.

Para publicar otra versión:

1. Cambia la versión en `pyproject.toml` y en `src/docscraper/__init__.py`, y
   ejecuta `uv lock` y `just docs`.
2. Sube el commit y su etiqueta (`git tag -a vX.Y.Z -m "docscraper X.Y.Z"`).
3. En la fórmula, cambia `url` a la nueva etiqueta y `sha256` a la salida de
   `curl -L <url> | shasum -a 256`.

---

## 2. Verificación de la Instalación

Una vez instalado, abre una nueva ventana de terminal y verifica:

```bash
docscraper --version
# Salida esperada: docscraper 0.1.1

docscraper --help
# Muestra la ayuda categorizada con Rich
```

Con `docscraper init` (o sin argumentos, en una terminal interactiva) se abre la **app de terminal** (guía en `docs/app.md` de la raíz del repositorio):
```bash
docscraper init
```

Para saber dónde escribe la DB, los logs y el corpus:

```bash
docscraper paths
docscraper paths --json
```

Las rutas completas y la interacción entre `-o`, `--db-path` y las variables
de entorno están en [paths.md](paths.md). La referencia de comandos está en
[cli.md](cli.md).

---

## 3. Circuito de Carga y Monitoreo en Vivo (Dashboard)

Para observar en tiempo real la carga del servicio (páginas por segundo, ETA, trabajos en cola vs en vuelo, workers y latencia de respuestas):

### Desde la Terminal (Modo Interactivo en Vivo)
```bash
# Monitorea la corrida activa actual o la más reciente:
docscraper top

# Monitorear una corrida específica por ID:
docscraper top run-20261023-xyz

# Ajustar la tasa de refresco (por ejemplo cada 0.5s):
docscraper top --rate 0.5

# Tomar una captura estática rápida (snapshot):
docscraper top --once
```

### Desde la app
Ejecuta `docscraper init` y pulsa `4` (Corridas).

### Desde la API Robyn (Control Plane)
- **Carga global del servicio:** `GET http://127.0.0.1:8080/v1/service/load`
- **Readiness probe:** `GET http://127.0.0.1:8080/ready`
- **Progreso en tiempo real por corrida:** `GET http://127.0.0.1:8080/v1/runs/:id/progress`
- **Streaming de eventos SSE:** `GET http://127.0.0.1:8080/v1/runs/:id/events`

---

## 4. Certificados SSL/TLS: Solución Multi-SO y Redes Corporativas

### El Problema Común en Python
En macOS (instalaciones oficiales de python.org) y en Windows bajo redes corporativas con proxies interceptores (Zscaler, Palo Alto, Cisco Umbrella), Python suele fallar con el error:
```
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate
```
Esto ocurre porque la librería estándar `certifi` solo incluye certificados de la Mozilla CA list y no consulta los certificados instalados en el sistema operativo ni los certificados de raíz empresarial.

### La Solución Implementada en docscraper: `truststore` (PEP 543)
`docscraper` integra la biblioteca oficial **`truststore`**:
1. Conecta Python directamente con el **Keychain de macOS**, el **Certificate Store de Windows (CryptoAPI)** y el **almacén de confianza del sistema en Linux**.
2. Al iniciar cualquier comando CLI, `truststore.inject_into_ssl()` inyecta automáticamente la validación del sistema operativo.
3. El cliente HTTP (`HttpClient`) utiliza contextos TLS nativos del sistema.

### Opciones Adicionales para Entornos Especiales

#### 1. Usar un Bundle CA Personalizado (Empresas / Proxies)
Si tu empresa provee un archivo `.pem` o `.crt` con el certificado de la CA raíz:
```bash
# Vía parámetro de línea de comandos:
docscraper crawl-links https://docs.example.com --ca-bundle /ruta/a/corp-ca.pem

# O vía variable de entorno permanente:
export DOCSCRAPER_HTTP_CA_BUNDLE="/ruta/a/corp-ca.pem"
```

#### 2. Deshabilitar Verificación SSL (Solo Entornos de Prueba / Proxies Locales)
```bash
docscraper crawl-links https://localhost:8443 --insecure
# O abreviado:
docscraper run-links urls.txt -k
```

---

## 5. Actualización y Desinstalación

Para actualizar a la última versión del repositorio:
```bash
uv tool install --force /ruta/al/proyecto
```

Para desinstalar globalmente:
```bash
uv tool uninstall docscraper
```
