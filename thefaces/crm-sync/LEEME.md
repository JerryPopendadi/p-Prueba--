# THE FACES · CRM · Arreglo de la sincronización

Kit preparado para arreglar el CRM (Apps Script sobre la Google Sheet de contactos) **sin tocar los datos** de la hoja.

> El ID de la hoja y el del script **no se escriben aquí**: este repositorio puede verlo otra gente. Se pegan en el momento, en el ordenador.

## Qué falla

| Síntoma | Hoja | CRM |
|---|---|---|
| Contactos | 161 | 95 |
| «Потенциальный партнёр» | 75 | 5 |
| Temporadas y días buenos y malos | — | no funciona |
| Gmail | — | error de autorización en `APP_SourceStatus` |

## Plan (unos 30 minutos con el ordenador)

### Paso 0 · Copia de seguridad (1 minuto)

- En la hoja: **Archivo → Hacer una copia**. Sirve solo de respaldo; se sigue trabajando en la original.
- En Apps Script: **Implementar → Gestionar implementaciones**. Apunta qué implementación es la del CRM, para seguir usando la misma dirección (URL).

### Paso 1 · Diagnóstico de solo lectura (5 minutos, no hace falta terminal)

1. Abre https://script.google.com y crea un **proyecto nuevo**. Tiene que ser un proyecto aparte, no el del CRM.
2. Pega el contenido de `diagnostico/DIAG_CRM.gs`.
3. Cambia `PEGAR_AQUI_EL_ID_DE_LA_HOJA` por el ID de la hoja: es la parte de la dirección que va entre `/d/` y `/`.
4. Ejecuta `diagnosticoCRM` y acepta los permisos de lectura.
5. Abre **Registro de ejecución**, copia todo el texto y pégalo en el chat.

El diagnóstico no muestra nombres, emails ni teléfonos: solo cifras, nombres de columnas y fórmulas. Con eso se ve enseguida:

- si se pierden filas por un límite fijo, por filas vacías o por un filtro;
- si los 75 socios están escritos de varias formas (espacios, «е/ё»…);
- cuántos se pierden al deduplicar solo por email: todos los contactos sin email acaban como uno solo;
- qué error exacto guarda `APP_SourceStatus` para Gmail;
- qué celdas de la pestaña de temporadas (gid 101) dan error (`#REF!`, `#N/A`…) y si hay fechas escritas como texto.

### Paso 2 · Bajar el código del CRM al ordenador (5 minutos)

- **Mac o Linux:** en la Terminal,

  ```
  bash preparar.sh
  ```

  Ejecútalo desde esta carpeta, o descárgalo antes.

- **Windows:** instala Node.js LTS (nodejs.org). Luego, en PowerShell:

  ```
  npm install -g @google/clasp@2.4.2
  clasp login
  mkdir $HOME\thefaces-crm
  cd $HOME\thefaces-crm
  clasp clone ID_DEL_SCRIPT
  ```

Antes de empezar, en los dos casos:

- Activa **Google Apps Script API** en https://script.google.com/home/usersettings, con la cuenta dueña del script.
- Busca el ID del script en **Apps Script → ⚙ Configuración del proyecto**.

### Paso 3 · Arreglo con Claude

- Conecta el ordenador a este chat desde la app de Claude: **Settings → Claude Code → Remote Control**, añadiendo la carpeta `thefaces-crm`.
- Otra opción es abrir `claude` dentro de `~/thefaces-crm`.

Con el código delante se integra lo que hay en `plantillas/`, adaptado a las columnas y funciones reales:

| Requisito | Cómo |
|---|---|
| Leer todas las filas | `getDataRange()`, sin números fijos de filas |
| Caché `APP_Cache` | Caché con versión y troceada (la caché de Google corta sin avisar a unos 100 KB), que se puede vaciar |
| Empresas sin email | La deduplicación usa ID → email → teléfono → empresa+nombre → número de fila; nunca se descarta una fila |
| Contadores | Se calculan de los datos recién leídos, comparando el estado sin fallar por espacios o «ё» |
| Gmail | `CRM_checkGmail()` dice si falta autorización; la dueña la renueva ejecutando una vez desde el editor |
| Botón | «Обновить» vacía la caché y vuelve a leer (`boton-actualizar.html`) |
| Fecha por fuente | Se guarda la fecha real del último éxito de cada fuente y se muestra «Google Таблица: 06.12.2026, 10:15 · Gmail: …» |
| Temporadas | Según el diagnóstico: fórmulas con error, fechas como texto o fechas que se pierden al enviarlas a la pantalla |

Un fallo típico que también se revisa: si el servidor devuelve fechas (`Date`) a la pantalla, `google.script.run` entrega `null` y la pantalla se queda vacía. Puede ser lo que rompe las temporadas.

### Paso 4 · Publicar sin cambiar la dirección

```
cd ~/thefaces-crm
clasp push
clasp version "Arreglo sincronización"
clasp deployments
clasp deploy -i ID_DE_LA_IMPLEMENTACION_ACTUAL -d "Arreglo sincronización"
```

- El último comando usa la implementación de siempre (la que apuntaste en el paso 0), así que la URL no cambia.
- Después: abrir el CRM, pulsar **Обновить** y comprobar **161 contactos y 75 potenciales socios**.

### Volver atrás si algo sale mal

```
cd ~/thefaces-crm
git checkout HEAD~1 -- .
clasp push
clasp deploy -i ID_DE_LA_IMPLEMENTACION_ACTUAL -d "Vuelta atrás"
```

O en Apps Script: **Implementar → Gestionar implementaciones → editar → elegir la versión anterior**.

## Reglas de este arreglo

- No se crea otro CRM. No se escribe, no se borra y no se reordena nada en `Контакты` ni en ninguna fuente original.
- Se mantienen el diseño, el ruso y todas las integraciones que ya existen.
- Las contraseñas nunca van al chat: el acceso es con `clasp login`, que usa la ventana de Google.
