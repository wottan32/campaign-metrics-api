def test_create_advertiser_returns_201(client):
    response = client.post("/advertisers", json={"name": "Prueba Uno"})
    assert response.status_code == 201
    assert response.json()["name"] == "Prueba Uno"
    assert response.json()["is_active"] is True
    

def test_create_advertiser_without_name_returns_422(client):
    response = client.post("/advertisers", json=___)
    assert response.status_code == ___