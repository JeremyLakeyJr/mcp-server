from friday_mcp_server.server import build_server


def test_build_server_returns_fastmcp_instance():
    server = build_server()

    assert server is not None
    assert server.__class__.__name__ == "FastMCP"
