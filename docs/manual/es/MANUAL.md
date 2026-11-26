# PCSnex — Manual de usuario

PCSnex muestra, en tiempo real, a qué servidores se conecta este PC: qué programa, qué dominio, qué IP, en qué país, con cuánto tráfico. Las conexiones se agrupan por programa (Chrome, Edge, OneDrive, los servicios de Windows…). Solo se leen los metadatos de las conexiones: el contenido del tráfico no se captura ni se descifra.

Los números naranjas de las imágenes corresponden a las listas numeradas del texto.

## Índice

1. [Antes de empezar](#1-antes-de-empezar)
2. [Primer inicio: idioma y términos de uso](#2-primer-inicio-idioma-y-términos-de-uso)
3. [Ajustes](#3-ajustes)
4. [La ventana principal](#4-la-ventana-principal)
5. [Iniciar y detener el monitor](#5-iniciar-y-detener-el-monitor)
6. [No fiables y Fiables](#6-no-fiables-y-fiables)
7. [La escala de peligrosidad](#7-la-escala-de-peligrosidad)
8. [Detalles y Detalle IP](#8-detalles-y-detalle-ip)
9. [Mapa](#9-mapa)
10. [Grafo](#10-grafo)
11. [Línea temporal](#11-línea-temporal)
12. [DNS](#12-dns)
13. [Alertas](#13-alertas)
14. [Puertos](#14-puertos)
15. [Perfil del programa](#15-perfil-del-programa)
16. [Traceroute](#16-traceroute)
17. [Sesiones, repetición, marcadores e informes](#17-sesiones-repetición-marcadores-e-informes)
18. [Exportar los datos y Limpiar todo](#18-exportar-los-datos-y-limpiar-todo)
19. [Paneles separados](#19-paneles-separados)
20. [Info y licencias](#20-info-y-licencias)
21. [Problemas frecuentes](#21-problemas-frecuentes)

---

## 1. Antes de empezar

Necesitas un PC con Windows 10 u 11. PCSnex no instala nada en el sistema ni ningún controlador.

PCSnex funciona de dos maneras:

- **sin derechos de administrador** ve cada conexión TCP con el programa que la abrió;
- **como administrador** ve además el **tráfico de cada conexión** (bytes de entrada y de salida), los **flujos UDP** (QUIC, DNS, VoIP, juegos…) y las **consultas DNS de cada programa**. Para ello usa Event Tracing for Windows, solo en lectura.

El botón **🛡 Reiniciar como administrador** de la columna izquierda vuelve a abrir el programa con derechos de administrador (Windows pide confirmación). Si PCSnex ya es administrador, el botón no aparece.

## 2. Primer inicio: idioma y términos de uso

En el primer inicio aparece una ventana que no se puede cerrar ni poner detrás de las demás.

![Elección del idioma](01-language.png)

1. **Elige el idioma**: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά o Shqip. Se puede cambiar después en la pestaña Ajustes.

![Términos de uso](02-terms.png)

1. **Lee los términos de uso** en el idioma elegido.
2. **Acepto** solo se activa después de desplazar el texto hasta el final. **Rechazo** cierra el programa.

La aceptación se guarda: la ventana vuelve solo si cambia la versión de los términos. Los términos se releen desde [Info y licencias](#20-info-y-licencias).

## 3. Ajustes

La pestaña **Ajustes** reúne las opciones y las descargas. Cada descarga empieza solo cuando pulsas su botón y se puede detener con **Interrumpir**.

![Ajustes](18-config.png)

1. **Tu ubicación** — el punto del que parten las líneas en el mapa y el país que usa la escala de peligrosidad. Lo más preciso es **⌖ Desde Windows (Wi-Fi/GPS)**, que usa el servicio de ubicación de Windows (normalmente a menos de 100 m). En el primer inicio PCSnex la pide solo. Si no: clic derecho en el mapa › **Fijar aquí mi posición**, los campos LATITUD, LONGITUD y NOMBRE con **Guardar ubicación**, o **Detectar desde mi IP pública** (solo orientativo).
2. **Base de datos de ciudades de IP · DB-IP City Lite** — asocia cada IP a su ciudad para dibujarla en el mapa. **Descargar / actualizar**, o **Elegir archivo .mmdb…**.
3. **Mapa vectorial · nivel ciudad** — **Descargar mapa** instala el mapa detallado (costas, ríos, fronteras, nombres de ciudades); sin él se ve la versión básica incluida. **Mapa oscuro** cambia los colores.

Más abajo:

- **Organizaciones de las IP · DB-IP ASN Lite** — la organización que gestiona cada IP (Google, Microsoft, un hosting desconocido…). Es la base del Grafo y de la columna Org / ASN.
- **Listas de reputación** — listas públicas de bloqueo de trackers, malware, nodos de salida **Tor** e indicaciones sobre proveedores **VPN**.
- **Detalle IP · rangos cloud** y **servicios con clave API** — listas de rangos cloud, permiso para el contacto activo (certificado TLS) y claves opcionales para VirusTotal, AbuseIPDB, Shodan e ipinfo.io. La clave de VirusTotal sirve también para la reputación de los programas (ver el [capítulo 15](#15-perfil-del-programa)).

![Ajustes, segunda parte](19-config-2.png)

1. **Firewall de Windows · reglas de PCSnex** — la lista de reglas creadas con *Bloquear en el firewall*. Todos sus nombres empiezan por "PCSnex - " y solo bloquean el tráfico saliente. Selecciona una regla y pulsa **Desbloquear seleccionada** para quitarla.
2. **Desbloquear todo** quita de una vez todas las reglas creadas por PCSnex.
3. **Idioma · Language** — el idioma de la interfaz.
4. **Buscar actualizaciones** comprueba, solo cuando lo pulsas, si hay una versión más nueva y muestra el enlace. No descarga nada.

## 4. La ventana principal

![Ventana principal](03-main.png)

1. **▶ Start monitor** inicia el monitor; mientras funciona, el mismo botón pasa a ser **■ Stop monitor**. Con el monitor detenido, debajo aparece **🗑 Limpiar todo**.
2. **🔖 Marcador** (solo con el monitor activo) marca un momento de la sesión con una nota (ver el [capítulo 17](#17-sesiones-repetición-marcadores-e-informes)).
3. **Datos:** **Exportar CSV · JSON · pcapng**, **Informe HTML**, **Informe PDF** y **Abrir carpeta de exportación**.
4. **📖 Manual** abre este manual en el idioma de la interfaz. En la ventana del manual, el cuadro de búsqueda (**Ctrl+F**) resalta todas las coincidencias: **Intro** o **F3** pasa a la siguiente, **Mayús+Intro** a la anterior, **Esc** vacía la búsqueda.
5. **Opciones:** **Ocultar consultas DNS** (quita las filas que son solo consultas DNS), **Direcciones locales en grafo y mapa** (muestra u oculta la red de casa y los routers locales de los traceroutes; las tablas muestran siempre todo), **DNS inverso de las IP** (busca un nombre para las IP que no lo tienen), **Pausar vista** (congela las listas para leerlas con calma).
6. **Estado:** los indicadores PC, ADMIN, DNS, BYTES y STREAM dicen qué puede ver el monitor: por ejemplo *ETW: tráfico y UDP* como administrador, *requiere administrador* sin serlo.
7. **Contadores:** Conexiones, Destinos, No fiables, Fiables, Tráfico por segundo.
8. **Pestañas:** Ajustes, No fiables, Fiables, Mapa, Grafo, Línea temporal, DNS, Alertas, Puertos, Sesiones. El número junto al nombre cuenta los elementos.
9. **Filtrar dominio, IP o app** (**Ctrl+F**) y el menú **ORDENAR**.
10. **Detalles** de la fila seleccionada, con los botones **⛔** (bloquear en el firewall), **⤳ Trace** (traceroute) y **Detalle IP**.
11. **Registro** con los mensajes del programa y las alertas más importantes.

Arriba a la izquierda está el nombre del PC; la barra inferior muestra el mensaje de estado, el sistema operativo, **F5 actualizar estado** y el enlace **Info y licencias**.

## 5. Iniciar y detener el monitor

1. Pulsa **▶ Start monitor**. Las conexiones aparecen enseguida en las listas, agrupadas por destino, con el programa que las abrió.
2. Usa el PC como siempre: cada programa que se conecta a internet aparece con sus destinos.
3. Pulsa **■ Stop monitor** para terminar. La sesión se guarda en la pestaña [Sesiones](#17-sesiones-repetición-marcadores-e-informes).

El nombre del programa es el del ejecutable (chrome.exe, onedrive.exe…). Los servicios de Windows, que funcionan todos dentro de *svchost.exe*, aparecen con el nombre real del servicio: por ejemplo *Cliente DNS* o *Windows Update*.

## 6. No fiables y Fiables

Cada destino (un dominio, o una IP cuando no se conoce el nombre) está en una de las dos listas: **No fiables** (todo destino nuevo empieza aquí) y **Fiables** (los que marcaste como fiables).

![Destinos no fiables](04-untrusted.png)

1. **✓ TRUST** en la primera columna pasa el destino a los fiables.
2. El **color** de la fila es la peligrosidad (ver el [capítulo 7](#7-la-escala-de-peligrosidad)); el punto ● indica conexiones todavía abiertas.
3. **Org / ASN** — la organización que gestiona la IP.
4. **Rep.** — la insignia de las listas de reputación: *tracker*, *malware*, *tor* o *vpn*.

Las demás columnas: IP resueltas, Puertos, App, Conn (número de conexiones), Tráfico, Primera y Última (horas). Clic en el título de una columna para ordenar A-Z, otro clic para Z-A.

![Destinos fiables](05-trusted.png)

1. **✕ UNTRUST** devuelve el destino a los no fiables.
2. **✕ Quitar confianza a todas** los devuelve todos, tras una confirmación. No se puede deshacer.

La lista de fiables se guarda y vale también para las sesiones siguientes.

## 7. La escala de peligrosidad

En la lista No fiables cada fila tiene un color que indica lo sospechoso que es el destino. PCSnex suma puntos por cada señal:

| Señal | Puntos |
|---|---|
| solo IP, sin nombre | +1 |
| organización desconocida (IP ausente de la base ASN) | +1 |
| país distinto del tuyo | +1 |
| DNS cifrado (DoH/DoT) | +1 |
| puerto inusual (no 80, 443, 53…) | +2 |
| proveedor VPN (orientativo) | +3 |
| tracker / publicidad en lista | +4 |
| nodo de salida Tor | +4 |
| malware en lista | +5 |

El color es el total, hasta 5: **0 blanco · 1 amarillo · 2 naranja · 3 rojo · 4 fucsia · 5 violeta**. En el panel Detalles, la línea *peligrosidad* explica qué señales han contribuido.

## 8. Detalles y Detalle IP

Selecciona una fila: el panel **Detalles** muestra si el destino es fiable, sus conexiones (y cuántas siguen abiertas), protocolos, puertos, las IP con el origen del nombre, la peligrosidad y las últimas conexiones con su programa.

El botón **Detalle IP** abre una ventana con todo lo que se puede saber sobre la IP:

![Detalle IP](06-ip-detail.png)

1. Los resultados, sección por sección: dominios vistos en esta IP, PTR (DNS inverso), rangos cloud, RDAP / WHOIS (bloque, país, titular, abuse), certificado TLS (solo con el **contacto activo** permitido) y los servicios con clave API configurados en Ajustes.
2. **Guardar detalle** guarda el resultado en un archivo JSON y en uno de texto.

PTR, dominios, rangos cloud y RDAP son pasivos: ningún contacto con la IP. El certificado TLS, en cambio, es un contacto activo: el PC se conecta a la IP.

## 9. Mapa

![Mapa](07-map.png)

El PC se dibuja en tu ubicación; desde allí sale una línea hacia la ciudad de cada destino: **verde** si es fiable, coloreada según la peligrosidad si no lo es. El grosor crece con los bytes por segundo; los puntos de color que van hacia el destino son el tráfico saliente, los blancos el entrante.

1. **Leyenda:** cuántas líneas fiables y no fiables, la escala de peligrosidad y el tráfico total.
2. **+ / −** zoom (también con la **rueda**). **Arrastra** para mover el mapa, **doble clic** para acercar.
3. **⌖** pide a Windows la posición actual y lleva el mapa allí. **⌂** vuelve al PC, **◯** muestra el mundo entero.
4. **◐** colorea los países según el tráfico intercambiado (más claro = más bytes).
5. **Todas / Fiables / No fiables** — qué líneas mostrar.
6. **✦ Solo conexiones nuevas** — desde ese momento muestra solo las conexiones que nacen después; pulsa de nuevo para volver a todas.
7. **Apps en el mapa** — marca los programas que quieres mostrar, con **Mostrar todas** y **Ocultar todas**. Doble clic en un programa abre su [perfil](#15-perfil-del-programa).

Clic en una línea o un punto: los detalles del destino. De lejos, los destinos cercanos se agrupan en una bola con el número de IP: clic para acercar allí. **Clic derecho** › **Fijar aquí mi posición**. **⧉** separa el mapa en una ventana aparte.

## 10. Grafo

![Grafo](08-graph.png)

El grafo muestra quién habla con quién: **PC → programa → organización (ASN) → destino**.

1. Arriba a la izquierda: cuántos programas, organizaciones y destinos, y cómo usar el grafo.
2. **Disposición:** **Jerárquico** (predeterminado, de arriba abajo), **Orgánico**, **Circular**, **Cuadrícula**; **Reducir cruces** busca la disposición con menos líneas cruzadas.
3. **⧉** separa el grafo en una ventana aparte; debajo están **+ / −**, **⌂** (ajustar a la ventana) y **⟳** (redistribuir).

**Clic** en un nodo lo resalta junto con sus vecinos. **Doble clic** en un programa o una organización cierra o abre la rama; doble clic en un programa abre su perfil. **Arrastra** los nodos para colocarlos. Por los enlaces corren los impulsos del tráfico como en el mapa. Cuando haces un [traceroute](#16-traceroute), los routers aparecen como nodos naranjas en la línea del destino.

## 11. Línea temporal

![Línea temporal](09-timeline.png)

La línea temporal muestra los bytes por segundo de cada programa en el tiempo: encima del eje el tráfico entrante (↓), debajo el saliente (↑). Se ve enseguida qué programa habla en segundo plano y cuál descarga. Elige la ventana de tiempo (**2, 5, 15 o 30 min**); clic en una entrada de la leyenda para ocultarla o mostrarla; pasa el ratón sobre el gráfico para leer los valores. Necesita el tráfico por conexión, es decir PCSnex como administrador.

## 12. DNS

![Consultas DNS](10-dns.png)

La pestaña **DNS** lista las consultas DNS con el programa que las hizo (como administrador).

1. **App** — el programa que pidió el nombre.
2. **Dominio**, tipo (A, AAAA, HTTPS…) y **Respuestas** (las IP).
3. **Resultado** — OK, o *NXDOMAIN* cuando el nombre no existe.

Algunos programas usan **DNS cifrado** (DoH/DoT): sus consultas no pasan por el DNS de Windows y no aparecen aquí. Cuando PCSnex lo detecta, genera una alerta.

## 13. Alertas

![Alertas](11-alerts.png)

La pestaña **Alertas** reúne los eventos que merecen atención.

1. **Tipo** de alerta:
   - nuevo *destino* no fiable, *nuevo país*, *puerto inusual*;
   - *reputación* (tracker o malware), *Tor / VPN*, *DNS cifrado*;
   - *sin firma* — un programa sin firma digital se conecta a Internet;
   - *firma no válida* — el archivo se modificó o el certificado no es fiable;
   - *programa del sistema* — PowerShell, rundll32, mshta, certutil y similares salen a la red; es más grave si los inició un documento (Word, Excel, un lector de PDF);
   - *entrante* — alguien desde Internet se conecta a un programa que escucha en el PC;
   - *conexión periódica* — un programa contacta el mismo destino a intervalos regulares, como hacen los malware que "llaman a casa" (pero también la telemetría y las actualizaciones).
2. **Detalle** — la explicación: por ejemplo quién inició el programa, su línea de comandos, cada cuánto se repite la conexión.
3. **Vaciar** borra la lista.

## 14. Puertos

![Puertos](12-ports.png)

La pestaña **Puertos** lista los programas **en escucha** en el PC, es decir, los que aceptan conexiones desde fuera, y las conexiones entrantes.

1. **Exposición:** *todas las interfaces* (en amarillo: accesible desde la red), *solo este PC* (127.0.0.1) o una sola dirección.
2. **Entrantes** — cuántas conexiones llegaron a ese puerto. En rojo los puertos con conexiones desde Internet.
3. **Desde** — las direcciones que se conectaron.

Clic en una fila para los detalles (quién inició el programa, la línea de comandos, las direcciones); doble clic para el perfil del programa.

## 15. Perfil del programa

Doble clic en un programa (en la lista del mapa, en el grafo o en la tabla de puertos) abre su perfil: icono, nombre, versión, empresa, destinos con su tráfico.

![Perfil del programa](13-profile.png)

1. **Programa:** descripción, producto, empresa, versión, PID, ruta del archivo (en amarillo si está fuera de Windows), **firma digital** (quién lo firmó, o *ausente* o *no válida*), el **servicio** en el caso de svchost y, para cada proceso, **quién lo inició** y la **línea de comandos**.
2. **VirusTotal** calcula la huella SHA-256 del archivo y la busca en VirusTotal (solo se envía la huella, nunca el archivo): cuántos motores lo marcan como malicioso. Necesita la clave en Ajustes; sin ella, se abre la página de VirusTotal en el navegador.
3. **⤳ Traceroute** traza el camino hacia los destinos del programa (ver el [capítulo 16](#16-traceroute)).
4. **⛔ Bloquear en el firewall** crea una regla de Windows que bloquea todo el tráfico saliente del programa (en svchost solo ese servicio). Tras una confirmación; el botón pasa a ser **✓ Desbloquear**. La regla se llama "PCSnex - …" y también se quita desde Ajustes.

**Abrir carpeta** abre la carpeta del archivo. También se puede bloquear un destino: selecciónalo y pulsa **⛔** en el panel Detalles (se bloquean sus IP para todos los programas). Sin derechos de administrador, Windows pide confirmación en cada cambio del firewall.

## 16. Traceroute

El traceroute muestra la cadena de routers entre el PC y el destino. Selecciona un programa (nodo del grafo, perfil) o un destino y pulsa **⤳ Trace**: PCSnex traza hasta 12 destinos del programa, unos 2 segundos cada uno, sin derechos de administrador.

![Ventana del traceroute](14-trace-window.png)

1. **Progreso:** cuántos destinos están completados y cuáles están en curso.
2. **Tabla** para cada destino: hop, IP, ms, operador (ASN), lugar y nombre. **\*** = el router no responde (es frecuente); en verde el destino alcanzado.
3. **Quitar del mapa y del grafo** borra todas las cadenas. **Cerrar** cierra la ventana.

Los trazados se suman: uno nuevo añade sus destinos sin quitar los anteriores.

![Traceroute en el grafo](15-trace-graph.png)

1. **⤳ Trace** en el panel Detalles. En el grafo los routers aparecen como nodos naranjas en la línea organización → destino; los comunes a varios destinos son un solo nodo, así se ve dónde se separan los caminos. Los routers que no responden no se dibujan; los locales solo con la opción *Direcciones locales en grafo y mapa*.

![Traceroute en el mapa](16-trace-map.png)

1. Al terminar el trazado, con la ventana abierta, en el mapa quedan solo los caminos, en **cian**: se dibujan un hop cada vez con sus números, un destino tras otro. Al llegar aparece *destino alcanzado* (o *el destino no responde*); a los 3 segundos el camino empieza de nuevo. Al cerrar la ventana el mapa vuelve a estar como antes.

Las posiciones de los routers vienen de la base de ciudades y para los routers de los grandes operadores suelen ser imprecisas: la cadena puede hacer zigzag. Las CDN hacen que el camino termine a menudo cerca de ti.

## 17. Sesiones, repetición, marcadores e informes

Cada monitorización, de Start a Stop, se guarda como **sesión** con todos sus eventos.

![Sesiones](17-sessions.png)

1. **PC y sesiones** — las sesiones guardadas con inicio, duración, conexiones, no fiables y la columna **Replay**. Selecciona una para ver el resumen a la derecha.
2. **Comparar** — selecciona dos sesiones con **Ctrl+clic**: destinos en común, nuevos y desaparecidos, nuevos programas, nuevas organizaciones y nuevos países.
3. **▶ Repetir** — con el monitor detenido, todas las vistas recorren la sesión como en directo. La barra inferior tiene reproducir y pausa, las velocidades **1x, 10x, 60x**, el cursor del tiempo con los marcadores y **■ Salir de la repetición**.
4. **Informe** — el informe HTML de la sesión, abierto en el navegador.
5. **PDF** — el mismo informe guardado directamente en PDF y abierto.

**Abrir** carga una sesión desde un archivo, **Eliminar** borra las seleccionadas (no se puede deshacer), **Abrir carpeta** abre la carpeta de las sesiones.

**Marcadores:** durante el monitor pulsa **🔖 Marcador**, escribe una nota (por ejemplo "abrí el programa X") y pulsa **Guardar marcador**. El marcador se guarda con la hora y una captura de la pantalla del PC.

## 18. Exportar los datos y Limpiar todo

- **Exportar CSV · JSON · pcapng** guarda las conexiones en tres formatos: CSV (hojas de cálculo), JSON y pcapng (se abre con Wireshark, solo metadatos). **Abrir carpeta de exportación** abre la carpeta.
- **Informe HTML** crea un archivo HTML de la sesión (la actual, la de la repetición o la elegida en Sesiones) y lo abre en el navegador: resumen, PC, mapa, destinos no fiables por peligrosidad con los motivos, fiables, tráfico por programa y por país, alertas y marcadores con capturas.
- **⎙ Informe PDF** crea el mismo informe directamente en PDF, con los colores claros de impresión, y lo abre. Hace falta Edge o Chrome (Windows tiene Edge).
- **🗑 Limpiar todo** (con el monitor detenido) borra conexiones, consultas DNS, alertas, mapa, grafo y línea temporal de la sesión actual, tras una confirmación. Las sesiones guardadas y la lista de fiables se conservan.

## 19. Paneles separados

Mapa, Grafo, Detalles y Apps en el mapa tienen arriba a la derecha el botón **⧉**: el panel se separa en una ventana propia, que puedes mover y redimensionar, por ejemplo en un segundo monitor, y sigue actualizándose. Para devolverlo a su sitio pulsa **⇲ Volver a acoplar**, cierra la ventana o pulsa **Volver a acoplar** en la pestaña vacía.

## 20. Info y licencias

Clic en **Info y licencias** en la barra inferior: versión, autor, licencia, datos y componentes de terceros con sus licencias y, con **Términos de uso**, los términos para releer. PCSnex es software libre, sin ninguna garantía.

![Info y licencias](20-about.png)

## 21. Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| Sin derechos de administrador… | Pulsa **🛡 Reiniciar como administrador** para el tráfico por conexión, el UDP y las consultas DNS de cada programa. |
| El tráfico se queda en 0 B | PCSnex tiene que ejecutarse como administrador. |
| Falta la base de ciudades | Ajustes › Base de datos de ciudades de IP › Descargar / actualizar. |
| Fija tu ubicación | Pulsa **⌖** en el mapa o Ajustes › **Desde Windows (Wi-Fi/GPS)**. Si Windows niega la ubicación: Configuración › Privacidad y seguridad › Ubicación, activa los servicios de ubicación y el acceso para aplicaciones de escritorio. |
| En el traceroute casi todos los hops son "*" | Muchos routers no responden o limitan sus respuestas: depende de la red, no del programa. Vuelve a intentarlo más tarde. |
| El bloqueo en el firewall no arranca | Confirma la solicitud de Windows (UAC); como administrador no se pide. |
| PDF no creado | Hace falta Edge o Chrome; si no, abre el informe HTML y usa *Imprimir › Guardar como PDF*. |
