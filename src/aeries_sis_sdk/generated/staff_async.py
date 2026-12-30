"""Generated file.

This file was created by `tools/generate_sdk.py` from the committed Aeries
contract snapshot. Do not edit it by hand because the next generation run will
replace it.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

class StaffAsyncNamespace:
    """Generated namespace for the `staff` Aeries API group."""

    def __init__(self, client: Any) -> None:
        """Store the parent client used to perform requests."""
        self._client = client

    async def create_staff_information_create(self, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Staff Information - Create ↑` endpoint.

        Summary: Security Area:

        Notes:
        - Security Area:
        - "Staff Data" - Insert
        - After a successful request, this end point returns HTTP status code 201, and the response body contains the "Staff" object that was just created.
        - If the Staff ID already exists, the end point returns HTTP 400 with the message “Staff ID {StaffID} already exists”.

        """
        path_params: dict[str, Any] = {}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.create_staff_information_create", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)

    async def get_staff_information(self, staff_id: str | int | None = None, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Staff Information` endpoint.

        Security area: "Staff Data"

        Notes:
        - If Staff ID is not passed, all staff records in the district will be returned.
        - If the API Security option Exclude Expired Accounts for Staff Data is enabled (a district-wide setting), staff whose only Aeries user (UGN) account is expired are not included in the results. Staff with no user account are still included. With this option on, lookup by HRID returns HTTP 404 for staff who have no user account.

        """
        path_params: dict[str, Any] = {"StaffID": staff_id}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.get_staff_information", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_staff_information_hrid_hrid(self, hrid: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Staff Information` endpoint.

        Security area: "Staff Data"

        Notes:
        - If Staff ID is not passed, all staff records in the district will be returned.
        - If the API Security option Exclude Expired Accounts for Staff Data is enabled (a district-wide setting), staff whose only Aeries user (UGN) account is expired are not included in the results. Staff with no user account are still included. With this option on, lookup by HRID returns HTTP 404 for staff who have no user account.

        """
        path_params: dict[str, Any] = {"HRID": hrid}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.get_staff_information_hrid_hrid", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def list_data_changes(self, year: str | int, month: str | int, day: str | int, hour: str | int, minute: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Staff Data Changes` endpoint.

        Summary: Staff Data Changes

        Notes:
        - Manually normalized because the upstream article section is not machine-regular.

        """
        path_params: dict[str, Any] = {"Year": year, "Month": month, "Day": day, "Hour": hour, "Minute": minute}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.list_data_changes", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def list_teacher_bridge(self, staff_id: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Staff Teacher Bridge` endpoint.

        Summary: Staff Teacher Bridge

        Notes:
        - Manually normalized because the upstream article section is not machine-regular.

        """
        path_params: dict[str, Any] = {"StaffID": staff_id}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.list_teacher_bridge", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def list_teachers(self, school_code: str | int, teacher_number: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Teacher Information` endpoint.

        Summary: Teacher Information

        Notes:
        - Manually normalized because the upstream article section is not machine-regular.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code, "TeacherNumber": teacher_number}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.list_teachers", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def update_staff_information_update(self, staff_id: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Staff Information - Update ↑` endpoint.

        Summary: Security Area:

        Notes:
        - Security Area:
        - "Staff Data" - Update
        - If the Staff ID does not exist, a new record will be created unless the customer has enabled the option to auto-generate new staff IDs. In this case, an error will be generated if the given Staff ID does not already exist. Creating a record this way also requires Insert permission; without it, the end point returns HTTP 401 “No permission to create new record”.
        - EmailAddress is saved to the staff record (STF.EM). Because Staff Information returns the email from the staff member’s Aeries user account (UGN.EM) when one exists, an updated EmailAddress may not appear in the response.

        """
        path_params: dict[str, Any] = {"StaffID": staff_id}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("staff.update_staff_information_update", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)
