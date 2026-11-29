"""Integration tests for the shared subject and topic catalog API."""

import pytest

from app.models.subject import Subject
from app.models.topic import Topic


@pytest.mark.asyncio
async def test_subjects_and_topics_are_listed_with_pagination(client, db_session):
    subject = Subject(name="Catalog Mathematics", description="Math")
    db_session.add(subject)
    await db_session.flush()
    topic_one = Topic(subject_id=subject.id, name="Algebra", grade="8")
    topic_two = Topic(subject_id=subject.id, name="Geometry", grade="8")
    db_session.add_all([topic_one, topic_two])
    await db_session.flush()

    subjects_response = await client.get("/api/v1/subjects?page=1&page_size=1")
    assert subjects_response.status_code == 200
    subjects = subjects_response.json()
    assert subjects["total"] == 1
    assert subjects["page_size"] == 1
    assert subjects["subjects"][0]["id"] == str(subject.id)

    topics_response = await client.get(
        f"/api/v1/subjects/{subject.id}/topics?page=2&page_size=1"
    )
    assert topics_response.status_code == 200
    topics = topics_response.json()
    assert topics["total"] == 2
    assert len(topics["topics"]) == 1
    assert topics["topics"][0]["subject_id"] == str(subject.id)

    topic_response = await client.get(f"/api/v1/topics/{topic_one.id}")
    assert topic_response.status_code == 200
    assert topic_response.json()["name"] == "Algebra"


@pytest.mark.asyncio
async def test_catalog_missing_resources_and_invalid_pagination(client):
    missing_id = "00000000-0000-0000-0000-000000000999"
    assert (await client.get(f"/api/v1/subjects/{missing_id}")).status_code == 404
    assert (await client.get(f"/api/v1/subjects/{missing_id}/topics")).status_code == 404
    assert (await client.get(f"/api/v1/topics/{missing_id}")).status_code == 404
    assert (await client.get("/api/v1/subjects?page=0")).status_code == 422
