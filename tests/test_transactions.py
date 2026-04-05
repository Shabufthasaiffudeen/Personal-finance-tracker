def _auth_headers(client):
	client.post("/auth/register", json={"email": "tx@example.com", "password": "secret123"})
	login = client.post("/auth/login", json={"email": "tx@example.com", "password": "secret123"})
	token = login.json()["access_token"]
	return {"Authorization": f"Bearer {token}"}


def test_transaction_crud(client):
	headers = _auth_headers(client)

	categories = client.get("/categories", headers=headers).json()
	food_category = next(item for item in categories if item["name"] == "Food")

	create_response = client.post(
		"/transactions",
		headers=headers,
		json={
			"amount": 120.5,
			"transaction_type": "expense",
			"description": "Grocery shopping",
			"category_id": food_category["id"],
			"occurred_at": "2026-04-03",
		},
	)
	assert create_response.status_code == 201
	transaction_id = create_response.json()["id"]

	list_response = client.get("/transactions", headers=headers)
	assert list_response.status_code == 200
	assert len(list_response.json()) == 1

	update_response = client.put(
		f"/transactions/{transaction_id}",
		headers=headers,
		json={"description": "Updated grocery bill"},
	)
	assert update_response.status_code == 200
	assert update_response.json()["description"] == "Updated grocery bill"

	delete_response = client.delete(f"/transactions/{transaction_id}", headers=headers)
	assert delete_response.status_code == 204
