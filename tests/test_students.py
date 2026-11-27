"""Integration tests for Student API."""

import pytest
from httpx import AsyncClient
from uuid import UUID

from app.main import app


@pytest.mark.asyncio
async def test_create_student():
    """Test creating a student."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/api/v1/students",
            json={
                "name": "Test Student",
                "grade": "8",
                "preferred_language": "en",
            },
        )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Student"
    assert data["grade"] == "8"
    assert data["preferred_language"] == "en"
    assert "id" in data
    assert "tutor_id" in data
    # Verify tutor_id is the demo tutor
    assert data["tutor_id"] == "00000000-0000-0000-0000-000000000001"


@pytest.mark.asyncio
async def test_list_students():
    """Test listing students."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Create a student first
        await client.post(
            "/api/v1/students",
            json={"name": "List Test Student", "grade": "8", "preferred_language": "hi"},
        )

        # List students
        response = await client.get("/api/v1/students")
    assert response.status_code == 200
    data = response.json()
    assert "students" in data
    assert "total" in data
    assert "page" in data
    assert "page_size" in data
    assert data["page"] == 1
    assert data["page_size"] == 20
    assert data["total"] >= 1
    assert len(data["students"]) >= 1


@pytest.mark.asyncio
async def test_get_student():
    """Test getting a specific student."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Create a student
        create_response = await client.post(
            "/api/v1/students",
            json={"name": "Get Test Student", "grade": "8", "preferred_language": "hinglish"},
        )
        student_id = create_response.json()["id"]

        # Get the student
        response = await client.get(f"/api/v1/students/{student_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == student_id
    assert data["name"] == "Get Test Student"
    assert data["preferred_language"] == "hinglish"


@pytest.mark.asyncio
async def test_get_nonexistent_student():
    """Test getting a non-existent student returns 404."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        fake_id = "00000000-0000-0000-0000-000000000999"
        response = await client.get(f"/api/v1/students/{fake_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_student():
    """Test updating a student."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Create a student
        create_response = await client.post(
            "/api/v1/students",
            json={"name": "Update Test Student", "grade": "8", "preferred_language": "en"},
        )
        student_id = create_response.json()["id"]

        # Update the student
        response = await client.patch(
            f"/api/v1/students/{student_id}",
            json={"name": "Updated Name", "grade": "9"},
        )
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == student_id
    assert data["name"] == "Updated Name"
    assert data["grade"] == "9"
    assert data["preferred_language"] == "en"  # unchanged


@pytest.mark.asyncio
async def test_update_nonexistent_student():
    """Test updating a non-existent student returns 404."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        fake_id = "00000000-0000-0000-0000-000000000999"
        response = await client.patch(
            f"/api/v1/students/{fake_id}",
            json={"name": "New Name"},
        )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_student():
    """Test deleting a student."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Create a student
        create_response = await client.post(
            "/api/v1/students",
            json={"name": "Delete Test Student", "grade": "8", "preferred_language": "en"},
        )
        student_id = create_response.json()["id"]

        # Delete the student
        response = await client.delete(f"/api/v1/students/{student_id}")
    assert response.status_code == 204

    # Verify it's deleted
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get(f"/api/v1/students/{student_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_nonexistent_student():
    """Test deleting a non-existent student returns 404."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        fake_id = "00000000-0000-0000-0000-000000000999"
        response = await client.delete(f"/api/v1/students/{fake_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_cross_tutor_access():
    """Test that students are scoped to tutor (demo tutor only)."""
    # This test verifies the current implementation uses a fixed demo tutor
    # In production, this would be the authenticated user's tutor_id
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Create a student
        create_response = await client.post(
            "/api/v1/students",
            json={"name": "Cross Tutor Test", "grade": "8", "preferred_language": "en"},
        )
        student_id = create_response.json()["id"]

        # Verify it's associated with demo tutor
        get_response = await client.get(f"/api/v1/students/{student_id}")
        assert get_response.status_code == 200
        assert get_response.json()["tutor_id"] == "00000000-0000-0000-0000-000000000001"