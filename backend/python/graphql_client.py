# Async GraphQL client built on httpx: supports single queries, request
# batching (array-of-operations POST), variable injection, and structured
# parsing of GraphQL `errors` entries into typed objects.

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import httpx


@dataclass
class GraphQLError:
    message: str
    path: Optional[List[Any]] = None
    locations: Optional[List[Dict[str, int]]] = None
    extensions: Optional[Dict[str, Any]] = None


@dataclass
class GraphQLResponse:
    data: Optional[Dict[str, Any]] = None
    errors: List[GraphQLError] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


class GraphQLTransportError(Exception):
    """Raised on non-GraphQL failures (HTTP/network errors)."""


class AsyncGraphQLClient:
    def __init__(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        timeout: float = 30.0,
    ) -> None:
        self._client = httpx.AsyncClient(
            base_url=endpoint, headers=headers, timeout=timeout
        )

    async def __aenter__(self) -> "AsyncGraphQLClient":
        return self

    async def __aexit__(self, *exc_info: Any) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        await self._client.aclose()

    async def execute(
        self,
        query: str,
        variables: Optional[Dict[str, Any]] = None,
        operation_name: Optional[str] = None,
    ) -> GraphQLResponse:
        """Execute a single GraphQL operation with injected variables."""
        payload: Dict[str, Any] = {"query": query, "variables": variables or {}}
        if operation_name:
            payload["operationName"] = operation_name
        body = await self._post(payload)
        return self._parse(body)

    async def execute_
