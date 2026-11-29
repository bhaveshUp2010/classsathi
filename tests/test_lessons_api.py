"""Integration tests for tutor-owned lesson routes."""

from uuid import UUID, uuid4

import pytest

from app.models.lesson import Lesson, LessonStatus
from app.models.subject import Subject
from app.models.tutor import Tutor

DEMO_TUTOR_ID = UUID("00000000-0000-0000-0000-000000000001")


@pytest.mark.asyncio
async def test_lesson_crud_and_tutor_ownership(client, db_session):
    subject = Subject(name="Lesson Mathematics")
    db_session.add(subject)
    await db_session.flush()

    create_response = await client.post(
        "/api/v1/lessons",
        json={
            "subject_id": str(subject.id),
            "title": "Linear equations",
            "content": "A lesson about equations.",
        },
    )
    assert create_response.status_code == 201
    created = create_response.json()
    lesson_id = created["id"]
    assert created["tutor_id"] == str(DEMO_TUTOR_ID)
    assert created["status"] == "draft"

    list_response = await client.get("/api/v1/lessons?page=1&page_size=1")
    assert list_response.status_code == 200
    assert list_response.json()["total"] == 1

    update_response = await client.patch(
        f"/api/v1/lessons/{lesson_id}",
        json={"status": "published", "title": "Updated lesson"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "published"

    other_tutor_id = uuid4()
    db_session.add(
        Tutor(
            id=other_tutor_id,
            name="Other Tutor",
            email="other@classsaathi.test",
            preferred_language="en",
        )
    )
    other_lesson = Lesson(
        tutor_id=other_tutor_id,
        subject_id=subject.id,
        title="Private lesson",
        content="Should not be visible.",
        status=LessonStatus.DRAFT,
    )
    db_session.add(other_lesson)
    await db_session.flush()
    assert (await client.get(f"/api/v1/lessons/{other_lesson.id}")).status_code == 404
    assert (await client.patch(
        f"/api/v1/lessons/{other_lesson.id}", json={"title": "Changed"}
    )).status_code == 404
    assert (await client.delete(f"/api/v1/lessons/{other_lesson.id}")).status_code == 404

    assert (await client.delete(f"/api/v1/lessons/{lesson_id}")).status_code == 204
    assert (await client.get(f"/api/v1/lessons/{lesson_id}")).status_code == 404


@pytest.mark.asyncio
async def test_lesson_validation_and_subject_reference(client, db_session):
    missing_subject = str(uuid4())
    response = await client.post(
        "/api/v1/lessons",
        json={
            "subject_id": missing_subject,
            "title": "Missing subject",
            "content": "This should fail.",
        },
    )
    assert response.status_code == 404

    invalid_body = await client.post(
        "/api/v1/lessons",
        json={
            "subject_id": missing_subject,
            "title": " ",
            "content": "valid",
            "duration_minutes": 0,
        },
    )
    assert invalid_body.status_code == 422

    subject = Subject(name="Patch Validation")
    db_session.add(subject)
    await db_session.flush()
    lesson_response = await client.post(
        "/api/v1/lessons",
        json={
            "subject_id": str(subject.id),
            "title": "Valid lesson",
            "content": "Lesson content",
        },
    )
    lesson_id = lesson_response.json()["id"]
    assert (await client.patch(f"/api/v1/lessons/{lesson_id}", json={})).status_code == 422
    assert (
        await client.patch(
            f"/api/v1/lessons/{lesson_id}",
            json={"subject_id": None},
        )
    ).status_code == 422
