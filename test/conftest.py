import pytest
import asyncio
import os

# Змушуємо asyncio використовувати стандартний селектор для тестів
@pytest.fixture(scope="session", autouse=True)
def event_loop():
    policy = asyncio.get_event_loop_policy()
    loop = policy.new_event_loop()
    yield loop
    loop.close()