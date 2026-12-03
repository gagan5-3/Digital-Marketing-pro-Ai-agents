# Ecosystem integration examples

All examples use synthetic data and local execution. Install the package first. Framework-specific examples are optional and require their respective packages; they are not certified integrations.

## LangChain

    from langchain_core.tools import tool
    from marketing_ai.service import execute

    @tool
    def marketing_content(topic: str, audience: str) -> dict:
        """Generate an offline editorial brief."""
        return execute("content", {"topic": topic, "audience": audience})

    print(marketing_content.invoke({"topic":"Bread","audience":"Home bakers"}))

## CrewAI

    from crewai.tools import tool
    from marketing_ai.service import execute

    @tool("Marketing content brief")
    def marketing_content(topic: str, audience: str) -> str:
        """Generate an offline editorial brief."""
        import json
        return json.dumps(execute("content", {"topic":topic,"audience":audience}))

Pass this tool to your agent's tools list. Model configuration and costs are managed by the caller.

## n8n

Run marketing-api locally after installing the api extra. Configure an HTTP Request node with POST to http://127.0.0.1:8000/agents/content/run and JSON body {"topic":"Bread","audience":"Home bakers"}. If n8n runs in a container, use an explicitly configured private network address instead of loopback. Do not expose the unauthenticated local API to the internet.

## MCP

Install the mcp extra and configure your MCP client to launch marketing-mcp using stdio. See interfaces.md. Use synthetic examples before supplying private data.
