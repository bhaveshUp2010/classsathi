"""Integration tests for learning materials and knowledge search routes."""

from uuid import uuid4

import pytest

from app.models.material import LearningMaterial
from app.models.subject import Subject
from app.models.topic import Topic


@pytest.mark.asyncio
async def test_material_crud_filters_and_omits_embeddings(client, db_session):
    subject = Subject(name="Material Science")
    db_session.add(subject)
    await db_session.flush()
    topic = Topic(subject_id=subject.id, name="Energy", grade="8")
    db_session.add(topic)
    await db_session.flush()

    create_response = await client.post(
        "/api/v1/materials",
        json={
            "subject_id": str(subject.id),
            "topic_id": str(topic.id),
            "content": "Energy can change from one form to another.",
            "language": "en",
            "source": "Science book",
            "material_metadata": {"chapter": 4},
        },
    )
    assert create_response.status_code == 201
    created = create_response.json()
    assert created["material_metadata"] == {"chapter": 4}
    assert "embedding" not in created

    listing = await client.get(
        f"/api/v1/materials?subject_id={subject.id}&language=en&page_size=1"
    )
    assert listing.status_code == 200
    assert listing.json()["total"] == 1
    assert listing.json()["materials"][0]["id"] == created["id"]

    material = await client.get(f"/api/v1/materials/{created['id']}")
    assert material.status_code == 200
    assert material.json()["content"].startswith("Energy can change")
    assert (await client.delete(f"/api/v1/materials/{created['id']}")).status_code == 204
    assert (await client.get(f"/api/v1/materials/{created['id']}")).status_code == 404


@pytest.mark.asyncio
async def test_material_validation_and_knowledge_search_is_explicitly_unavailable(
    client,
    db_session,
):
    subject = Subject(name="Material Validation")
    other_subject = Subject(name="Different Subject")
    db_session.add_all([subject, other_subject])
    await db_session.flush()
    topic = Topic(subject_id=other_subject.id, name="Unrelated topic", grade="8")
    db_session.add(topic)
    await db_session.flush()

    invalid_reference = await client.post(
        "/api/v1/materials",
        json={
            "subject_id": str(subject.id),
            "topic_id": str(topic.id),
            "content": "Content",
        },
    )
    assert invalid_reference.status_code == 404

    invalid_content = await client.post(
        "/api/v1/materials",
        json={"subject_id": str(subject.id), "content": "   "},
    )
    assert invalid_content.status_code == 422

    missing = await client.get(f"/api/v1/materials/{uuid4()}")
    assert missing.status_code == 404

    search = await client.post("/api/v1/knowledge/search", json={"query": "energy"})
    assert search.status_code == 501
    assert "not implemented" in search.json()["detail"]
