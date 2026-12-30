"""Generated file.

This file was created by `tools/generate_sdk.py` from the committed Aeries
contract snapshot. Do not edit it by hand because the next generation run will
replace it.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

class PreEnrollmentAsyncNamespace:
    """Generated namespace for the `pre_enrollment` Aeries API group."""

    def __init__(self, client: Any) -> None:
        """Store the parent client used to perform requests."""
        self._client = client

    async def pre_enroll_inactive_student(self, student_id: str | int, next_school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Pre-Enroll Inactive Student` endpoint.

        Summary: The Pre-Enroll Inactive Student endpoint provides the ability to create a Pre-Enroll student record from an inactive STU record and place the resulting new pre-enrolled record in a desired school.

        Security area: "Trigger Student Pre-Enrollment" - Update

        Notes:
        - The Pre-Enroll Inactive Student endpoint provides the ability to create a Pre-Enroll student record from an inactive STU record and place the resulting new pre-enrolled record in a desired school.
        - The {StudentID} value determines which student will be pre-enrolled.
        - The {NextSchoolCode} value determines where the student will be pre-enrolled.
        - A student record must be inactive to be pre-enrolled to another school utilizing this endpoint.

        """
        path_params: dict[str, Any] = {"StudentID": student_id, "NextSchoolCode": next_school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("pre_enrollment.pre_enroll_inactive_student", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)

    async def pre_enroll_student(self, student_id: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Pre-Enroll Student` endpoint.

        Summary: The Pre-Enroll Student endpoint allows a student to be transferred as a pre-enrolled student to their approved school for the next school year.

        Security area: "Trigger Student Pre-Enrollment" - Insert

        Notes:
        - The Pre-Enroll Student endpoint allows a student to be transferred as a pre-enrolled student to their approved school for the next school year.
        - The NextSchool field of the active record determines where the student will be pre-enrolled.
        - A student record must be active to be pre-enrolled to another school. If the student has more than one active record, the system picks one of them: first by the CALPADS enrollment status mapped from the record’s Prog code (lowest code first; a Prog code with no mapping counts as 10), then by the earliest enter date on the record’s open current-year enrollment record (a record without one comes after a record that has one), then by the earliest school enter date. It is not necessarily the most recent record.
        - Any existing pre-enrolled records for the student at schools other than the Next School are removed: they are deleted if Aeries allows the student record to be deleted; otherwise their inactive status is set to “R”. This happens even if the new pre-enrolled record can’t be created. There should only ever be one pre-enrolled record for a student at a given time.

        """
        path_params: dict[str, Any] = {"StudentID": student_id}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("pre_enrollment.pre_enroll_student", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)

    async def pre_enroll_student_to_a_chosen_school(self, student_id: str | int, next_school: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Pre-Enroll Student to a Chosen School` endpoint.

        Summary: The Pre-Enroll Student to a Chosen School endpoint pre-enrolls a student into a school you specify, instead of the Next School already on the student’s record.

        Security area: "Trigger Student Pre-Enrollment" - Insert

        Notes:
        - The Pre-Enroll Student to a Chosen School endpoint pre-enrolls a student into a school you specify, instead of the Next School already on the student’s record.
        - Important: This end point uses the HTTP GET verb, but it changes data in Aeries.
        - The end point handles the student based on the records they already have, in this order: If the student already has a record at NextSchool, no new record is created. An inactive record there is changed to pre-enrolled; an active or pre-enrolled record is left as is. Pre-enrolled records at other schools are removed. Otherwise, if the student has one or more active records, the Next School on all of the student’s active records is changed to NextSchool, and then the standard Pre-Enroll Student process runs (see above). Otherwise, if the student has a pre-enrolled record at another school, the most recently changed pre-enrolled record is copied to NextSchool as a pre-enrolled record, and then all of the student’s pre-enrolled records at other schools, including the one just copied, are removed. Otherwise, the student’s most recent inactive record is copied to NextSchool as a pre-enrolled record. If that record is already at NextSchool, it is marked as pre-enrolled instead.
        - Removed pre-enrolled records are deleted if Aeries allows the student record to be deleted; otherwise their inactive status is set to “R”.

        """
        path_params: dict[str, Any] = {"StudentID": student_id, "NextSchool": next_school}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("pre_enrollment.pre_enroll_student_to_a_chosen_school", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)
