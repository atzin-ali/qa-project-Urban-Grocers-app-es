import data
import sender_stand_request


def get_new_user_token():
    user_body = data.user_body.copy()
    response = sender_stand_request.create_new_user(user_body)
    auth_token = response.json()['authToken']
    return auth_token


def get_kit_body(name):
    kit_body = data.kit_body.copy()
    kit_body['name'] = name
    return kit_body


def assert_positive_response(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 201, \
        f"Se esperaba el código 201, se recibió {response.status_code}"
    assert response.json()['name'] == kit_body['name'], \
        "El campo 'name' de la respuesta no coincide con el de la solicitud"


def assert_negative_response_400(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 400, \
        f"Se esperaba el código 400, se recibió {response.status_code}"


# Test 1: El número permitido de caracteres (1)
def test_name_min_length_1_char():
    kit_body = get_kit_body(data.one_letter)
    assert_positive_response(kit_body)


# Test 2: El número permitido de caracteres (511)
def test_name_max_length_511_chars():
    kit_body = get_kit_body(data.five_hundred_eleven_letters)
    assert_positive_response(kit_body)


# Test 3: El número de caracteres es menor que la cantidad permitida (0)
def test_name_empty_string():
    kit_body = get_kit_body(data.empty_string)
    assert_negative_response_400(kit_body)


# Test 4: El número de caracteres es mayor que la cantidad permitida (512)
def test_name_over_max_length_512_chars():
    kit_body = get_kit_body(data.five_hundred_twelve_letters)
    assert_negative_response_400(kit_body)


# Test 5: Se permiten caracteres especiales
def test_name_special_characters():
    kit_body = get_kit_body(data.special_characters)
    assert_positive_response(kit_body)


# Test 6: Se permiten espacios
def test_name_with_spaces():
    kit_body = get_kit_body(data.name_with_spaces)
    assert_positive_response(kit_body)


# Test 7: Se permiten números
def test_name_numeric_string():
    kit_body = get_kit_body(data.numeric_string)
    assert_positive_response(kit_body)


# Test 8: El parámetro no se pasa en la solicitud
def test_name_parameter_missing():
    kit_body = data.empty_body.copy()
    assert_negative_response_400(kit_body)


# Test 9: Se ha pasado un tipo de parámetro diferente (número)
def test_name_wrong_type_number():
    kit_body = get_kit_body(data.number_value)
    assert_negative_response_400(kit_body)