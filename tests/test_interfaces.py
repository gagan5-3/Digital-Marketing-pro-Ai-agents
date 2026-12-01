import asyncio
import json
import pytest
from fastapi.testclient import TestClient
from mcp.shared.memory import create_connected_server_and_client_session
from marketing_ai.api import app
from marketing_ai.mcp_server import server
from marketing_ai.service import TASKS, execute
from marketing_ai.examples import EXAMPLES

client = TestClient(app)

@pytest.mark.parametrize("task", TASKS)
def test_rest(task):
    assert client.get(f"/agents/{task}/example").json() == EXAMPLES[task]
    response = client.post(f"/agents/{task}/run", json=EXAMPLES[task])
    assert response.status_code == 200
    assert response.json()["evidence"] == execute(task, EXAMPLES[task])

def test_errors():
    assert client.get("/health").status_code == 200
    assert client.get("/agents").json()["agents"] == list(TASKS)
    assert client.post("/agents/unknown/run", json={}).status_code == 404
    assert client.post("/agents/seo/run", json={}).status_code == 422

def test_mcp_protocol():
    async def check():
        async with create_connected_server_and_client_session(server._mcp_server) as session:
            tools = await session.list_tools()
            assert set(TASKS) | {"agent_examples"} == {t.name for t in tools.tools}
            for task in TASKS:
                result = await session.call_tool(task, {"data": EXAMPLES[task]})
                assert not result.isError, task
                payload = result.structuredContent
                if payload is None:
                    payload = json.loads(result.content[0].text)
                assert payload["evidence"] == execute(task, EXAMPLES[task])
    asyncio.run(check())
