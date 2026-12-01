---
title: Cómo actualizar el archivo robots.txt
source_url: https://developers.google.com/crawling/docs/robots-txt/submit-updated-robots-txt?hl=es-419
tech: google-crawling
version: adhoc
scraped_at: '2026-11-23T20:42:37.644943Z'
content_hash: 3578ca4ec195a0be0160f74c7da201fa6adcbe0a8f4e2d4a1b081fffa0aae402
breadcrumbs: []
parent: null
order: 0
license: CC BY 4.0
---

# Cómo actualizar el archivo robots.txt <a id="update-your-robots.txt-file"></a>


  Para actualizar las reglas de tu archivo robots.txt existente, descarga una copia de ese archivo
  desde tu sitio y realiza los cambios necesarios. Luego, sube el archivo actualizado a tu sitio.
## Cómo descargar el archivo robots.txt <a id="download-your-robots.txt-file"></a>


  Puedes descargar el archivo robots.txt de varias maneras, por ejemplo:
- 
    Navega al archivo robots.txt, por ejemplo, `https://example.com/robots.txt`, y copia su contenido en un archivo de texto nuevo, en la computadora. Asegúrate de seguir los lineamientos
    relacionados con el
    [formato de archivo](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt?hl=es-419#format_location)
    cuando crees el archivo local nuevo.
  
- Descarga una copia real del archivo robots.txt con una herramienta como cURL. Por ejemplo:
curl https://example.com/robots.txt -o robots.txt
- 
    Usa el [informe de robots.txt](https://support.google.com/webmasters/answer/6062598?hl=es-419) de Search Console para copiar el contenido de tu archivo robots.txt, que luego puedes pegar en un archivo en tu computadora.
  

## Cómo editar el archivo robots.txt <a id="edit-your-robots.txt-file"></a>


  Abre el archivo robots.txt que descargaste de tu sitio en un editor de texto y realiza los cambios necesarios en las reglas. Asegúrate de utilizar la [sintaxis correcta](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt?hl=es-419#create_rules) y de guardar el archivo con la codificación UTF-8.
## Cómo subir el archivo robots.txt <a id="upload-your-robots.txt-file"></a>


  Sube el nuevo archivo robots.txt al directorio raíz de tu sitio como un archivo de texto llamado robots.txt. La manera en que debes subir un archivo a tu sitio depende, en gran medida, de la plataforma y del servidor. Consulta nuestras sugerencias y obtén ayuda para [subir un archivo robots.txt a tu sitio](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt?hl=es-419#upload).
## Cómo actualizar la caché de robots.txt de Google <a id="refresh-googles-robots.txt-cache"></a>


  Durante el proceso de rastreo automático, los rastreadores de Google detectan los cambios que realizaste en el archivo robots.txt y actualizan la versión almacenada en caché cada 24 horas. Si necesitas actualizar la caché más rápido, usa la función **Solicitar un nuevo rastreo** del [informe de robots.txt](https://support.google.com/webmasters/answer/6062598?hl=es-419).