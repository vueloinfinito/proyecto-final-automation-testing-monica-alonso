# Proyecto Final — Framework de Automatización de Pruebas

Framework de testing automatizado en **Python** que combina pruebas de **UI** (Selenium WebDriver sobre [SauceDemo](https://www.saucedemo.com/)) y pruebas de **API** (Requests sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/)), con patrón **Page Object Model**, datos de prueba externos (CSV/JSON), reporte HTML con capturas de pantalla, logging y ejecución en CI con GitHub Actions.

Proyecto final integrador del curso de Automation Testing — **Mónica Alonso**. Es la continuación de la [pre-entrega](https://github.com/vueloinfinito/pre-entrega-automation-testing-monica-alonso), que automatizaba tres flujos de SauceDemo (login, catálogo y carrito).

## Propósito

- Automatizar flujos completos de una aplicación web (login, catálogo, carrito y checkout) y de una API pública (GET, POST, PUT, DELETE).
- Mantener el código ordenado y fácil de ampliar: la lógica de cada pantalla vive en un Page Object y los tests solo describen el escenario y las verificaciones.
- Generar evidencias claras: reporte HTML, capturas de las pruebas que fallan y un log detallado.

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing, parametrización y marcadores |
| Selenium WebDriver (Chrome) | Automatización de UI |
| Requests | Pruebas de API |
| pytest-html | Reporte HTML autocontenido |
| Git / GitHub | Control de versiones y repositorio |
| GitHub Actions | Integración continua (opcional de la consigna) |

## Estructura del proyecto

```text
proyecto-final-automation-testing-monica-alonso/
├── pages/                    # Page Object Model
│   ├── base_page.py          #   acciones comunes (esperas, clic, escribir, leer)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                   # Pruebas de interfaz (Selenium)
│   │   ├── test_login.py         # login data-driven (CSV) + logout
│   │   ├── test_catalogo.py      # catálogo y ordenamiento
│   │   ├── test_carrito.py       # agregar / quitar productos
│   │   ├── test_checkout.py      # compra completa y datos incompletos (JSON)
│   │   └── test_evidencia_fallo.py  # falla intencional opcional para ver capturas
│   └── api/
│       └── test_posts.py         # GET, POST, PUT, DELETE y encadenamiento
├── data/                     # Datos de prueba externos
│   ├── login_cases.csv
│   ├── checkout_cases.json
│   └── api_cases.json
├── utils/
│   ├── config.py             # URLs, timeouts, carpetas, modo headless
│   ├── logger.py             # logging a archivo y consola
│   ├── data_reader.py        # lectura de CSV y JSON
│   └── api_client.py         # cliente HTTP con log de cada petición
├── docs/
│   └── casos_de_prueba.md    # casos de prueba documentados
├── reports/                  # reporte HTML (reporte.html)
├── screenshots/              # capturas de pruebas fallidas
├── logs/                     # test_run.log
├── .github/workflows/tests.yml
├── conftest.py               # fixtures, capturas automáticas y hooks de reporte
├── pytest.ini                # configuración de pytest y del reporte HTML
├── requirements.txt
└── README.md
```

## Instalación de dependencias

Requisitos: Python 3.10 o superior, Google Chrome, Git y conexión a Internet. Selenium Manager descarga el driver de Chrome automáticamente.

### Windows (PowerShell o CMD)

```bash
git clone https://github.com/vueloinfinito/proyecto-final-automation-testing-monica-alonso.git
cd proyecto-final-automation-testing-monica-alonso
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux / macOS

```bash
git clone https://github.com/vueloinfinito/proyecto-final-automation-testing-monica-alonso.git
cd proyecto-final-automation-testing-monica-alonso
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

Todos los comandos se ejecutan desde la raíz del proyecto. El reporte HTML se genera siempre en `reports/reporte.html` (está configurado en `pytest.ini`).

```bash
pytest                      # toda la suite (UI + API)
pytest -m ui                # solo pruebas de interfaz
pytest -m api               # solo pruebas de API
pytest -m negative          # solo escenarios negativos
pytest tests/ui/test_login.py   # un archivo puntual
```

Modo sin ventana (útil en CI o si no querés ver el navegador):

```bash
HEADLESS=true pytest            # Linux / macOS
$env:HEADLESS="true"; pytest    # PowerShell
```

Para ver cómo queda una falla en el reporte (captura + log) existe una prueba de demostración desactivada por defecto:

```bash
RUN_FAILURE_DEMO=1 pytest -m demo_failure            # Linux / macOS
$env:RUN_FAILURE_DEMO=1; pytest -m demo_failure      # PowerShell
```

## Cómo interpretar los reportes generados

**Reporte HTML — `reports/reporte.html`.** Abrilo con cualquier navegador.
- El encabezado resume cuántas pruebas pasaron, fallaron o se omitieron y el tiempo total.
- La tabla de resultados muestra, por cada test: estado (`Passed` / `Failed`), nombre y **duración**. Podés filtrar por estado con las casillas de arriba.
- Al expandir una prueba fallida vas a ver el mensaje del `assert`, el log de esa prueba y la **captura de pantalla** del momento del error, junto con la URL en la que estaba el navegador.

**Capturas — `screenshots/`.** Cada prueba de UI que falla guarda una imagen con el formato `AAAAMMDD_HHMMSS_nombre_del_test.png`, por ejemplo `20261203_154210_test_login_con_distintos_datos_LOGIN-02_.png`.

**Log — `logs/test_run.log`.** Registra, con fecha y hora, el inicio y fin de cada test, cada acción de los Page Objects (clics, textos escritos, URLs abiertas), cada petición de API (método, URL, datos enviados, código y tiempo de respuesta) y el resultado final de cada prueba. Si algo falla, buscá el nombre del test en el log para ver qué pasos ocurrieron justo antes.

**En GitHub Actions.** Cada ejecución del workflow guarda `reports/`, `screenshots/` y `logs/` como artefacto descargable (`evidencias-de-ejecucion`) en la pestaña *Actions* → ejecución → *Artifacts*.

## Casos cubiertos

Detalle completo en [`docs/casos_de_prueba.md`](docs/casos_de_prueba.md).

| Área | Pruebas | Tipo |
|---|---|---|
| Login | 5 conjuntos de datos desde CSV (1 exitoso, 4 negativos) y logout | UI, data-driven |
| Catálogo | encabezado y controles, listado de 6 productos, orden por precio ascendente/descendente | UI |
| Carrito | agregar 1 producto, agregar 2 productos, quitar producto | UI |
| Checkout | compra completa y 3 casos con datos faltantes desde JSON | UI, data-driven |
| API Posts | listar, obtener (3 ids válidos), inexistentes (3 ids, 404), crear (POST), actualizar (PUT), eliminar (DELETE) | API |
| API encadenada | usuario → sus posts → comentarios del primer post | API |

## Decisiones de diseño

- **Independencia entre pruebas:** cada test de UI abre su propio Chrome (fixture `driver`) e inicia su propia sesión, así que la falla de uno no afecta a los demás.
- **Page Object Model:** los localizadores y las acciones están en `pages/`; los tests no contienen selectores.
- **Esperas explícitas** (`WebDriverWait`) en lugar de `sleep`, para que la ejecución sea consistente.
- **Datos externos:** las credenciales de prueba y los datos de checkout/API se leen de `data/`, de modo que agregar un caso es agregar una fila.
- **Configuración por variables de entorno:** `HEADLESS`, `BASE_URL` y `API_BASE_URL` se pueden cambiar sin editar el código.

## Cómo agregar una prueba nueva

1. Si hay una pantalla nueva, crear su clase en `pages/` heredando de `BasePage`.
2. Crear (o ampliar) un archivo en `tests/ui/` o `tests/api/` y marcar la prueba con `@pytest.mark.ui` o `@pytest.mark.api`.
3. Si necesita varios conjuntos de datos, agregarlos en `data/` y usar `@pytest.mark.parametrize`.

## Control de versiones

El desarrollo se hizo con ramas por funcionalidad que se fusionaron a `main` con commits descriptivos:

| Rama | Contenido |
|---|---|
| `feature/page-object-model` | Configuración, logger y Page Objects; migración de la pre-entrega |
| `feature/pruebas-ui-data-driven` | Login con CSV, checkout con JSON, escenarios negativos |
| `feature/pruebas-api` | Cliente HTTP y pruebas con Requests |
| `feature/reportes-y-logging` | Reporte HTML, capturas con fecha/hora y log |
| `feature/ci-github-actions` | Workflow de integración continua |
| `docs/readme-y-casos-de-prueba` | README y documentación de casos de prueba |

La etiqueta `pre-entrega` marca el estado del proyecto entregado anteriormente.

## Credenciales de prueba

Las de SauceDemo son públicas y están pensadas para práctica (`standard_user` / `secret_sauce`). No uses contraseñas personales en estas pruebas.
