def test_register_and_login(client):
	register_response = client.post(
		"/auth/register",
		json={"email": "student@example.com", "password": "secret123"},
	)
	assert register_response.status_code == 200

	login_response = client.post(
		"/auth/login",
		json={"email": "student@example.com", "password": "secret123"},
	)
	assert login_response.status_code == 200
	assert "access_token" in login_response.json()


def test_register_duplicate_email(client):
	payload = {"email": "duplicate@example.com", "password": "secret123"}
	client.post("/auth/register", json=payload)

	duplicate_response = client.post("/auth/register", json=payload)
	assert duplicate_response.status_code == 400
