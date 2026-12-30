"""Deprecated method names kept for callers of the 0.2.0 namespace surface.

`grades.get_student_grades` and `students.get_update_test_scores` came from an
upstream capture that gave no verb for two POST-only endpoints, so they sent
GET. The corrected operations are `grades.update_grades` and
`students.update_test_scores`. The old names stay for one release as aliases
that warn and forward to the corrected operation.
"""

from __future__ import annotations

import asyncio

import pytest
from tests.integration.test_generated_namespaces import (
    RecordingAsyncClient,
    RecordingClient,
)

from aeries_sis_sdk.generated import ASYNC_NAMESPACE_REGISTRY, NAMESPACE_REGISTRY

ALIASES = [
    ("grades", "get_student_grades", "grades.update_grades", {"school_code": 994}),
    ("students", "get_update_test_scores", "students.update_test_scores", {}),
]


@pytest.mark.parametrize(("category", "old_name", "operation_id", "kwargs"), ALIASES)
def test_sync_alias_warns_and_calls_the_corrected_operation(
    category: str, old_name: str, operation_id: str, kwargs: dict[str, object]
) -> None:
    """The old sync name should warn and send the corrected POST operation."""

    client = RecordingClient()
    namespace = NAMESPACE_REGISTRY[category](client)
    with pytest.warns(DeprecationWarning, match=old_name):
        getattr(namespace, old_name)(**kwargs, json=[{"x": 1}])
    assert client.calls[0][0] == operation_id
    assert client.calls[0][1]["json"] == [{"x": 1}]


@pytest.mark.parametrize(("category", "old_name", "operation_id", "kwargs"), ALIASES)
def test_async_alias_warns_and_calls_the_corrected_operation(
    category: str, old_name: str, operation_id: str, kwargs: dict[str, object]
) -> None:
    """The old async name should warn and send the corrected POST operation."""

    client = RecordingAsyncClient()
    namespace = ASYNC_NAMESPACE_REGISTRY[category](client)
    with pytest.warns(DeprecationWarning, match=old_name):
        asyncio.run(getattr(namespace, old_name)(**kwargs))
    assert client.calls[0][0] == operation_id
