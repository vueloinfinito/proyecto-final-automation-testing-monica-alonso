# Casos de prueba — Proyecto Final de Automation Testing

**Alumna:** Mónica Alonso
**Aplicaciones bajo prueba:** SauceDemo (UI) — https://www.saucedemo.com/ · JSONPlaceholder (API) — https://jsonplaceholder.typicode.com/
**Herramientas:** Python, Pytest, Selenium WebDriver, Requests, pytest-html, GitHub Actions

La estructura de esta documentación sigue el modelo de entregable del curso (ID, objetivo, tipo, pasos, datos de prueba y resultado esperado), adaptada a pruebas automatizadas: la última columna indica qué test del repositorio ejecuta cada caso. El resultado real de cada ejecución queda en `reports/reporte.html`.

## 1. Alcance y estrategia

**Alcance:** login/logout, catálogo, carrito y checkout de SauceDemo; recurso `/posts` (y relacionados `/users` y `/comments`) de JSONPlaceholder.

**Estrategia:**
- Pruebas funcionales de UI con Page Object Model, cada una con navegador y sesión propios.
- Pruebas de API con validación de código de estado, estructura y contenido del JSON.
- Escenarios positivos y negativos; datos parametrizados desde `data/`.
- Evidencia: reporte HTML, captura automática en fallos (con fecha/hora y nombre del test) y log de ejecución.

## 2. Casos de prueba de UI

| ID | Objetivo | Tipo | Pasos | Datos de prueba | Resultado esperado | Test automatizado |
|---|---|---|---|---|---|---|
| UI-01 | Iniciar sesión con credenciales válidas | Positivo | 1. Abrir SauceDemo 2. Ingresar usuario y clave 3. Login | `standard_user` / `secret_sauce` (LOGIN-01) | Se muestra el inventario con el encabezado "Products" | `test_login_con_distintos_datos[LOGIN-01]` |
| UI-02 | Rechazar usuario bloqueado | Negativo | Igual a UI-01 | `locked_out_user` / `secret_sauce` (LOGIN-02) | Error "Sorry, this user has been locked out" | `test_login_con_distintos_datos[LOGIN-02]` |
| UI-03 | Rechazar credenciales inexistentes | Negativo | Igual a UI-01 | `usuario_inexistente` / `clave_incorrecta` (LOGIN-03) | Error "Username and password do not match any user in this service" | `test_login_con_distintos_datos[LOGIN-03]` |
| UI-04 | Exigir contraseña | Negativo | Ingresar solo usuario y presionar Login | `standard_user` / vacío (LOGIN-04) | Error "Password is required" | `test_login_con_distintos_datos[LOGIN-04]` |
| UI-05 | Exigir usuario | Negativo | Ingresar solo contraseña y presionar Login | vacío / `secret_sauce` (LOGIN-05) | Error "Username is required" | `test_login_con_distintos_datos[LOGIN-05]` |
| UI-06 | Cerrar sesión | Positivo | 1. Login 2. Abrir menú 3. Logout | `standard_user` | Se vuelve al formulario de login | `test_logout_vuelve_al_login` |
| UI-07 | Verificar encabezado y controles del catálogo | Positivo | Login y observar la pantalla | `standard_user` | Título "Swag Labs", encabezado "Products", menú y selector de orden visibles | `test_catalogo_muestra_encabezado_y_controles` |
| UI-08 | Verificar listado de productos | Positivo | Login y leer el listado | `standard_user` | 6 productos; el primero con nombre y precio con formato `$` | `test_catalogo_lista_productos_con_nombre_y_precio` |
| UI-09 | Ordenar por precio | Positivo | Login y elegir "Price (low to high)" y luego "Price (high to low)" | — | Precios ordenados de menor a mayor / de mayor a menor | `test_catalogo_ordena_por_precio` (2 variantes) |
| UI-10 | Agregar un producto al carrito | Positivo | 1. Login 2. Agregar el primer producto 3. Abrir carrito | `standard_user` | Contador en 1 y el producto aparece en el carrito | `test_agregar_primer_producto_actualiza_badge_y_carrito` |
| UI-11 | Agregar dos productos | Positivo | Agregar los dos primeros productos y abrir el carrito | `standard_user` | Contador en 2 y ambos productos listados en orden | `test_agregar_dos_productos_los_lista_en_el_carrito` |
| UI-12 | Quitar un producto desde el carrito | Positivo | Agregar un producto, abrir el carrito y presionar Remove | `standard_user` | El carrito queda vacío | `test_quitar_producto_desde_el_carrito_lo_elimina` |
| UI-13 | Completar una compra | Positivo | 1. Agregar producto 2. Carrito → Checkout 3. Completar datos 4. Continue 5. Finish | Monica / Alonso / 1425 (`checkout_cases.json`) | El resumen muestra el producto y el total; mensaje "Thank you for your order!" | `test_compra_completa_muestra_confirmacion` |
| UI-14 | Checkout sin nombre | Negativo | Igual a UI-13 dejando el nombre vacío | CHK-N1 | Error "First Name is required"; no avanza al resumen | `test_checkout_con_datos_incompletos_muestra_error[CHK-N1]` |
| UI-15 | Checkout sin apellido | Negativo | Igual a UI-13 dejando el apellido vacío | CHK-N2 | Error "Last Name is required" | `test_checkout_con_datos_incompletos_muestra_error[CHK-N2]` |
| UI-16 | Checkout sin código postal | Negativo | Igual a UI-13 dejando el código postal vacío | CHK-N3 | Error "Postal Code is required" | `test_checkout_con_datos_incompletos_muestra_error[CHK-N3]` |

## 3. Casos de prueba de API

| ID | Objetivo | Tipo | Petición | Datos de prueba | Resultado esperado | Test automatizado |
|---|---|---|---|---|---|---|
| API-01 | Listar posts | Positivo | `GET /posts` | — | 200, `Content-Type` JSON, lista de 100 posts con `userId`, `id`, `title`, `body` | `test_listar_posts_devuelve_100_con_estructura_valida` |
| API-02 | Obtener un post existente | Positivo | `GET /posts/{id}` | ids 1, 50 y 100 | 200 y el JSON tiene el `id` pedido, título no vacío y `userId` entero | `test_obtener_post_existente` (3 variantes) |
| API-03 | Obtener un post inexistente | Negativo | `GET /posts/{id}` | ids 0, 101 y 99999 | 404 y cuerpo `{}` | `test_obtener_post_inexistente_devuelve_404` (3 variantes) |
| API-04 | Crear un post | Positivo | `POST /posts` con JSON | `new_post` de `api_cases.json` | 201, el JSON devuelto refleja los datos enviados y trae un `id` entero | `test_crear_post_devuelve_201_y_refleja_los_datos` |
| API-05 | Actualizar un post | Positivo | `PUT /posts/1` con JSON | `updated_post` | 200 y el JSON devuelto coincide con lo enviado | `test_actualizar_post_con_put_devuelve_los_datos_nuevos` |
| API-06 | Eliminar un post | Positivo | `DELETE /posts/1` | — | 200 y cuerpo `{}` | `test_eliminar_post_devuelve_200_y_cuerpo_vacio` |
| API-07 | Flujo encadenado | Positivo | `GET /users/1` → `GET /posts?userId=` → `GET /posts/{id}/comments` | id obtenido en cada paso | Los posts pertenecen al usuario y los comentarios al primer post, con email válido | `test_flujo_encadenado_usuario_posts_y_comentarios` |

> JSONPlaceholder simula las escrituras (POST, PUT, DELETE) pero no las guarda: por eso las pruebas verifican la respuesta del servidor y no consultan el recurso después.

## 4. Ejecución y resultados

Cada ejecución genera `reports/reporte.html` con el estado y la duración de cada caso, las capturas de los fallos y el log de cada prueba; `logs/test_run.log` conserva el detalle paso a paso. Para el resumen de la última corrida, abrir el reporte o la pestaña *Actions* del repositorio.

## 5. Limitaciones y mejoras posibles

- Las pruebas dependen de sitios públicos de práctica; una caída o un cambio en ellos puede producir fallas ajenas al framework.
- Solo se ejecuta en Chrome. Se podría parametrizar el navegador para cubrir Firefox y Edge.
- Se podrían sumar pruebas de usuarios especiales de SauceDemo (`problem_user`, `performance_glitch_user`) y ejecución en paralelo con `pytest-xdist`.
