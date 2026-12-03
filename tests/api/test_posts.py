"""Pruebas de API sobre JSONPlaceholder (https://jsonplaceholder.typicode.com).

Cubren GET, POST, PUT y DELETE, validan código de estado, estructura y
contenido del JSON, escenarios de éxito y de error, y un flujo encadenado.
"""

import pytest

from utils.api_client import ApiClient
from utils.data_reader import read_json

API_DATA = read_json("api_cases.json")
POST_FIELDS = {"userId", "id", "title", "body"}


@pytest.fixture
def api():
    """Cliente HTTP nuevo para cada test (sin estado compartido)."""
    client = ApiClient()
    yield client
    client.close()


# --- GET -------------------------------------------------------------------
@pytest.mark.api
def test_listar_posts_devuelve_100_con_estructura_valida(api):
    response = api.get("/posts")

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    posts = response.json()
    assert isinstance(posts, list) and len(posts) == 100
    assert all(POST_FIELDS <= set(post) for post in posts)


@pytest.mark.api
@pytest.mark.parametrize("post_id", API_DATA["valid_post_ids"])
def test_obtener_post_existente(api, post_id):
    response = api.get(f"/posts/{post_id}")

    assert response.status_code == 200
    post = response.json()
    assert POST_FIELDS <= set(post)
    assert post["id"] == post_id
    assert isinstance(post["title"], str) and post["title"]
    assert isinstance(post["userId"], int)


@pytest.mark.api
@pytest.mark.negative
@pytest.mark.parametrize("post_id", API_DATA["missing_post_ids"])
def test_obtener_post_inexistente_devuelve_404(api, post_id):
    response = api.get(f"/posts/{post_id}")

    assert response.status_code == 404
    assert response.json() == {}


# --- POST / PUT / DELETE ---------------------------------------------------
@pytest.mark.api
def test_crear_post_devuelve_201_y_refleja_los_datos(api):
    payload = API_DATA["new_post"]
    response = api.post("/posts", json=payload)

    assert response.status_code == 201
    created = response.json()
    assert isinstance(created["id"], int)
    for field, value in payload.items():
        assert created[field] == value, f"El campo '{field}' no coincide."


@pytest.mark.api
def test_actualizar_post_con_put_devuelve_los_datos_nuevos(api):
    payload = API_DATA["updated_post"]
    response = api.put(f"/posts/{payload['id']}", json=payload)

    assert response.status_code == 200
    assert response.json() == payload


@pytest.mark.api
def test_eliminar_post_devuelve_200_y_cuerpo_vacio(api):
    response = api.delete("/posts/1")

    assert response.status_code == 200
    assert response.json() == {}


# --- Encadenamiento --------------------------------------------------------
@pytest.mark.api
def test_flujo_encadenado_usuario_posts_y_comentarios(api):
    """Cada petición usa un dato obtenido en la anterior."""
    user_response = api.get("/users/1")
    assert user_response.status_code == 200
    user_id = user_response.json()["id"]

    posts_response = api.get("/posts", params={"userId": user_id})
    assert posts_response.status_code == 200
    posts = posts_response.json()
    assert posts, "El usuario debería tener al menos un post."
    assert all(post["userId"] == user_id for post in posts)

    first_post_id = posts[0]["id"]
    comments_response = api.get(f"/posts/{first_post_id}/comments")
    assert comments_response.status_code == 200
    comments = comments_response.json()
    assert comments, "El post debería tener comentarios."
    assert all(comment["postId"] == first_post_id for comment in comments)
    assert all("@" in comment["email"] for comment in comments)
