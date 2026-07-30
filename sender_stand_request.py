import requests

import configuration


def create_new_user(user_body):
    response = requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
        json=user_body
    )
    return response


def post_new_client_kit(kit_body, auth_token):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}"
    }
    response = requests.post(
        configuration.URL_SERVICE + configuration.KITS_PATH,
        json=kit_body,
        headers=headers
    )
    return response