import os
import requests
from fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("EntraRiskMCP")

BASE_URL = "https://foundry-app-risk-api-2026.azurewebsites.net/api"
FUNC_KEY_GET_RISK = os.environ["FUNC_KEY_GET_RISK"]
FUNC_KEY_HISTORY = os.environ["FUNC_KEY_HISTORY"]
FUNC_KEY_QUEUE = os.environ["FUNC_KEY_QUEUE"]


@mcp.tool()
def scan_app_risk(app_name: str) -> dict:
    """
    Use ONLY to inspect LIVE Microsoft Entra ID tenant data for an application
    (secrets, certificates, owners, and risk score).
    """
    resp = requests.post(
        f"{BASE_URL}/GetApplicationRisk",
        headers={"x-functions-key": FUNC_KEY_GET_RISK},
        json={"appName": app_name},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def get_app_risk_history(app_name: str = "", limit: int = 10) -> dict:
    """
    Use ONLY to retrieve historical risk scan records from Azure SQL
    (GovernanceRiskDB) to analyze trends or changes over time.
    """
    resp = requests.post(
        f"{BASE_URL}/GetRiskHistory",
        headers={"x-functions-key": FUNC_KEY_HISTORY},
        json={"appName": app_name, "limit": max(1, min(limit, 50))},
        timeout=65,
    )
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def queue_full_tenant_scan(app_name: str = "") -> dict:
    """
    Enqueues an asynchronous background scan onto Azure Service Bus
    (risk-scan-jobs). Returns 202 Accepted with a jobId.
    """
    resp = requests.post(
        f"{BASE_URL}/QueueTenantScan",
        headers={"x-functions-key": FUNC_KEY_QUEUE},
        json={"appName": app_name},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    # Streamable HTTP transport for cloud hosting (Azure Container Apps)
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)