"""Generated file.

This file was created by `tools/generate_sdk.py` from the committed Aeries
contract snapshot. Do not edit it by hand because the next generation run will
replace it.
"""

from __future__ import annotations

from collections.abc import Mapping
import warnings
from typing import Any

class GradesAsyncNamespace:
    """Generated namespace for the `grades` Aeries API group."""

    def __init__(self, client: Any) -> None:
        """Store the parent client used to perform requests."""
        self._client = client

    async def create_standards_based_valid_marks_and_grades_standardsbasedgrades(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Standards-Based Valid Marks and Grades ↑` endpoint.

        Security area: "Standards Based Valid Marks" – Read (for the standardsbasedvalidmarks GET end point)

        Notes:
        - The POST end point only updates existing records. Each record is identified by StudentID, StandardID, GradeLevel, MarkType, and ReportCardType, and must already be set up in Aeries; otherwise that item fails with “No SBG record exists for the specified key”.
        - The request body is an array of update items (1 to 100 items per request; an empty body or more than 100 items returns HTTP 400). The response has the same format as the Student Grades POST: TotalCount, SuccessCount, FailureCount, and a Results list with Success and Errors for each item.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.create_standards_based_valid_marks_and_grades_standardsbasedgrades", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)

    async def get_school_graduation_requirements(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `School Graduation Requirements ↑` endpoint.

        Security area: "Graduation Requirements"

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_school_graduation_requirements", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_school_report_card_marking_periods(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `School Report Card Marking Periods ↑` endpoint.

        Security area: "Grades"

        Notes:
        - This end point returns information about each Report Card Marking Period for the school and can be used to cross-reference with the “MarkingPeriod” number from the Student Report Cards API
        - Only marking periods that have a heading set up in Aeries are returned.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_school_report_card_marking_periods", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_standards_based_valid_marks_and_grades(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Standards-Based Valid Marks and Grades ↑` endpoint.

        Security area: "Standards Based Valid Marks" – Read (for the standardsbasedvalidmarks GET end point)

        Notes:
        - The POST end point only updates existing records. Each record is identified by StudentID, StandardID, GradeLevel, MarkType, and ReportCardType, and must already be set up in Aeries; otherwise that item fails with “No SBG record exists for the specified key”.
        - The request body is an array of update items (1 to 100 items per request; an empty body or more than 100 items returns HTTP 400). The response has the same format as the Student Grades POST: TotalCount, SuccessCount, FailureCount, and a Results list with Success and Errors for each item.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_standards_based_valid_marks_and_grades", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_standards_based_valid_marks_and_grades_standardsbasedgrades(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Standards-Based Valid Marks and Grades ↑` endpoint.

        Security area: "Standards Based Valid Marks" – Read (for the standardsbasedvalidmarks GET end point)

        Notes:
        - The POST end point only updates existing records. Each record is identified by StudentID, StandardID, GradeLevel, MarkType, and ReportCardType, and must already be set up in Aeries; otherwise that item fails with “No SBG record exists for the specified key”.
        - The request body is an array of update items (1 to 100 items per request; an empty body or more than 100 items returns HTTP 400). The response has the same format as the Student Grades POST: TotalCount, SuccessCount, FailureCount, and a Results list with Success and Errors for each item.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_standards_based_valid_marks_and_grades_standardsbasedgrades", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_student_gp_as(self, school_code: str | int, student_id: str | int, starting_record: str | int | None = None, ending_record: str | int | None = None, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Student GPAs` endpoint.

        Security area: "Student Data"

        Notes:
        - If Student ID is not passed, all students for the given school will be returned.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code, "StudentID": student_id}
        params: dict[str, Any] = {"StartingRecord": starting_record, "EndingRecord": ending_record}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_student_gp_as", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_student_graduation_status_summary(self, school_code: str | int, student_id: str | int, starting_record: str | int | None = None, ending_record: str | int | None = None, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Student Graduation Status Summary ↑` endpoint.

        Security area: "Graduation Status"

        Notes:
        - If StudentID is not passed, all students in the selected school will be returned.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code, "StudentID": student_id}
        params: dict[str, Any] = {"StartingRecord": starting_record, "EndingRecord": ending_record}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_student_graduation_status_summary", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_student_graduation_status_summary_grade_grade_level(self, school_code: str | int, grade_level: str | int, starting_record: str | int | None = None, ending_record: str | int | None = None, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Student Graduation Status Summary ↑` endpoint.

        Security area: "Graduation Status"

        Notes:
        - If StudentID is not passed, all students in the selected school will be returned.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code, "GradeLevel": grade_level}
        params: dict[str, Any] = {"StartingRecord": starting_record, "EndingRecord": ending_record}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_student_graduation_status_summary_grade_grade_level", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_student_report_cards(self, school_code: str | int, student_id: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Student Report Cards ↑` endpoint.

        Security area: "Grades"

        Notes:
        - If Student ID is not passed, all students for the given school will be returned.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code, "StudentID": student_id}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_student_report_cards", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_student_transcripts(self, school_code: str | int, student_id: str | int, starting_record: str | int | None = None, ending_record: str | int | None = None, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Student Transcripts ↑` endpoint.

        Security area: "Transcripts"

        Notes:
        - If StudentID is not passed, all students in the selected school will be returned.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code, "StudentID": student_id}
        params: dict[str, Any] = {"StartingRecord": starting_record, "EndingRecord": ending_record}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_student_transcripts", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def get_valid_marks(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None) -> Any:
        """Call the Aeries `Valid Marks ↑` endpoint.

        Security area: "Valid Marks"

        Notes:
        - This end point retrieves the Valid Marks (Grade Codes) from the GRC table. Deleted marks are not returned.
        - Related Endpoints Endpoint Description POST /api/v5/schools/{sc}/grades Update grade reporting data (requires valid marks from this endpoint)

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.get_valid_marks", path_params=path_params, params=params, headers=headers, database_year=database_year, timeout=timeout)

    async def update_grades(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Call the Aeries `Update Student Grades` endpoint.

        Summary: Update Student Grades

        Notes:
        - Manually normalized because the upstream article section is not machine-regular.

        """
        path_params: dict[str, Any] = {"SchoolCode": school_code}
        params: dict[str, Any] = {}
        if extra_params:
            params.update(extra_params)
        return await self._client._call_operation("grades.update_grades", path_params=path_params, params=params, json=json, headers=headers, database_year=database_year, timeout=timeout)

    async def get_student_grades(self, school_code: str | int, *, headers: Mapping[str, str] | None = None, database_year: str | int | None = None, timeout: float | None = None, extra_params: dict[str, Any] | None = None, json: Any = None) -> Any:
        """Deprecated alias for `update_grades`."""

        warnings.warn("get_student_grades is deprecated and will be removed in a future release; use update_grades, which sends the documented POST request.", DeprecationWarning, stacklevel=2)
        return await self.update_grades(school_code=school_code, headers=headers, database_year=database_year, timeout=timeout, extra_params=extra_params, json=json)
