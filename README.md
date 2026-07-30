# Urban Grocers — Pruebas de creación de kit personal (campo `name`)

## Descripción del proyecto

Suite de pruebas automatizadas en Python + pytest para el endpoint
`POST /api/v1/kits` del servicio Urban Grocers, enfocada en la validación
del campo `name` al crear un kit personal (asociado a un usuario/a, no a
una tarjeta). El proyecto cubre la lista de comprobación completa de
límites de longitud, tipos de dato, caracteres especiales y parámetros
faltantes para este campo.

## Fuente de documentación

La documentación de la API utilizada como referencia para los endpoints,
parámetros y códigos de respuesta esperados es la documentación interna
del servicio (estilo apiDoc), específicamente las secciones:
- `Main.User` — `POST /api/v1/users` (creación de usuario/a).
- Kits — `POST /api/v1/kits` (creación de kit por usuario/a o por tarjeta).

## Tecnologías y técnicas utilizadas

- **Python 3** como lenguaje del proyecto.
- **pytest** como framework de pruebas (cada caso es una función con
  prefijo `test_`, descubierta automáticamente por pytest).
- **requests** para el envío de solicitudes HTTP (POST) a la API.
- Separación de responsabilidades en módulos: configuración de endpoints
  (`configuration.py`), datos de prueba (`data.py`), envío de solicitudes
  (`sender_stand_request.py`) y las pruebas en sí
  (`create_kit_name_kit_test.py`).
- Funciones auxiliares reutilizables (`get_new_user_token`,
  `get_kit_body`, `assert_positive_response`, `assert_negative_response_400`)
  para evitar duplicación de código entre pruebas.
- Uso de `.copy()` sobre los diccionarios base de `data.py` antes de
  modificarlos, para no alterar los datos originales entre pruebas.

Cada prueba:
1. Crea un usuario o usuaria nuevo (`POST /api/v1/users`) y obtiene su `authToken`.
2. Envía una solicitud para crear un kit personal (`POST /api/v1/kits`), pasando
   el encabezado `Authorization: Bearer {authToken}`.
3. Verifica el código de respuesta y, en los casos positivos, que el campo
   `name` de la respuesta coincida con el enviado.

## Archivos

- `configuration.py` — URL base y rutas de los endpoints.
- `data.py` — cuerpos de solicitud base (usuario y kit).
- `sender_stand_request.py` — funciones que envían las solicitudes HTTP.
- `create_kit_name_kit_test.py` — lista de comprobación completa (9 pruebas).
- `.gitignore`
- `README.md`

## Cómo ejecutar las pruebas

1. Instalar dependencias:
   ```
   pip install requests pytest
   ```
2. Ejecutar toda la suite:
   ```
   pytest create_kit_name_kit_test.py -v
   ```
3. Para ejecutar una sola prueba:
   ```
   pytest create_kit_name_kit_test.py::test_name_min_length_1_char -v
   ```

## Resultado esperado

De las 9 pruebas de la lista de comprobación, 5 pasan y 4 fallan. Los fallos
son un resultado esperado: reflejan defectos reales del servicio bajo prueba,
no errores en las pruebas.

| # | Caso | Resultado | Nota |
|---|------|-----------|------|
| 1 | 1 carácter | PASSED | |
| 2 | 511 caracteres | PASSED | |
| 3 | 0 caracteres (cadena vacía) | FAILED | Se esperaba 400, se recibió 201 — no se valida el límite inferior |
| 4 | 512 caracteres | FAILED | Se esperaba 400, se recibió 201 — no se valida el límite superior |
| 5 | Caracteres especiales | PASSED | |
| 6 | Espacios | PASSED | |
| 7 | Números (como texto) | PASSED | |
| 8 | Parámetro `name` ausente | FAILED | Se esperaba 400, se recibió 500 — error no controlado del servidor |
| 9 | Tipo de dato incorrecto (número) | FAILED | Se esperaba 400, se recibió 201 — no se valida el tipo de dato |
