def test_create_task_integration(test_client):
    register_response = test_client.post(
        "/auth/register",
        json={
            "email": "integration@example.com",
            "password": "strong_password",
        },
    )
    assert register_response.status_code == 201

    token = register_response.json()["access_token"]

    create_task_response = test_client.post(
        "/tasks",
        json={"title": "New task", "description": "Task description"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert create_task_response.status_code == 200
    body = create_task_response.json()
    assert body["id"] > 0
    assert body["title"] == "New task"
    assert body["description"] == "Task description"
