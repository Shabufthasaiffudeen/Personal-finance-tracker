def _auth_headers(client):
	client.post("/auth/register", json={"email": "summary@example.com", "password": "secret123"})
	login = client.post("/auth/login", json={"email": "summary@example.com", "password": "secret123"})
	token = login.json()["access_token"]
	return {"Authorization": f"Bearer {token}"}


def test_monthly_summary_and_budget_alert(client):
	headers = _auth_headers(client)
	categories = client.get("/categories", headers=headers).json()

	food_category = next(item for item in categories if item["name"] == "Food")
	salary_category = next(item for item in categories if item["name"] == "Salary")

	client.post(
		"/transactions",
		headers=headers,
		json={
			"amount": 3000,
			"transaction_type": "income",
			"description": "Monthly salary",
			"category_id": salary_category["id"],
			"occurred_at": "2026-04-01",
		},
	)

	client.post(
		"/transactions",
		headers=headers,
		json={
			"amount": 450,
			"transaction_type": "expense",
			"description": "Food spend",
			"category_id": food_category["id"],
			"occurred_at": "2026-04-02",
		},
	)

	budget_response = client.post(
		"/summary/budgets",
		headers=headers,
		json={"category_id": food_category["id"], "month": "2026-04", "monthly_limit": 400},
	)
	assert budget_response.status_code == 201

	summary_response = client.get("/summary/2026-04", headers=headers)
	assert summary_response.status_code == 200
	payload = summary_response.json()
	assert payload["total_income"] == 3000
	assert payload["total_expenses"] == 450

	alerts_response = client.get("/summary/2026-04/alerts", headers=headers)
	assert alerts_response.status_code == 200
	alerts = alerts_response.json()["alerts"]
	assert len(alerts) == 1
	assert "Budget exceeded" in alerts[0]["message"]
