import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from main import app
from uuid import uuid4

BASE_URL = "http://testserver"

@pytest.mark.asyncio
async def test_create_book():
    async with AsyncClient(transport=ASGITransport(app=app), base_url=BASE_URL) as ac:
        payload = {"title": "Test", "author": "Author", "status": "available", "year": 2024}
        response = await ac.post("/books/", json=payload)
    assert response.status_code == 201
    await asyncio.sleep(0.5) # Пауза для стабільності на Windows

@pytest.mark.asyncio
async def test_get_books_pagination():
    async with AsyncClient(transport=ASGITransport(app=app), base_url=BASE_URL) as ac:
        response = await ac.get("/books/", params={"limit": 2, "offset": 0})
    assert response.status_code == 200
    await asyncio.sleep(0.5)

@pytest.mark.asyncio
async def test_get_non_existent_book():
    fake_id = uuid4()
    async with AsyncClient(transport=ASGITransport(app=app), base_url=BASE_URL) as ac:
        response = await ac.get(f"/books/{fake_id}")
    assert response.status_code == 404
    await asyncio.sleep(0.5)