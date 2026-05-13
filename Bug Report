Bug 001: "All Regions" filter returns no results
•	Title: Selecting "All Regions" in the dropdown clears the table instead of resetting the view.
•	Steps to reproduce:
1.	Open the dashboard.
2.	Filter by any region (e.g., "Eagle Ford").
3.	Switch the dropdown back to "All Regions."
•	Expected behavior: The table should reset and show all jobs in the dataset.
•	Actual behavior: The table goes completely blank.
•	Severity: High. It’s a major usability issue because the only way to reset the filter is to refresh the entire page.
•	Layer: Cross-layer. The frontend sends "All Regions" as a literal string in the query parameter, which the backend tries to match against the data and fails.
*************************************************************************************************************************************************************
Bug 002: API filtering is strictly case-sensitive
•	Title: Job filtering fails if query parameters don't match the database casing exactly.
•	Steps to reproduce:
1.	Call the API directly using lowercase: GET /api/jobs?status=active.
2.	Observe the response is [].
3.	Call again with exact database casing: GET /api/jobs?status=Active.
•	Expected behavior: The API should be case-insensitive (e.g., "active" and "Active" should return the same data).
•	Actual behavior: It only returns data for exact string matches.
•	Severity: Medium. This makes the integration brittle. If labels change in the UI or data is entered differently in the DB, the filters break.
•	Layer: Backend. The FastAPI logic needs to normalize strings before comparison.
*************************************************************************************************************************************************************
Bug 003: No fallback for status badge styling
•	Title: Status badges fail to style correctly if the backend returns unexpected casing or new status names.
•	Steps to reproduce:
1.	Intercept the API response and change a status to "on-hold" or "active" (all lowercase).
2.	View the job row in the UI.
•	Expected behavior: The status should have a default badge style even if the specific color mapping fails.
•	Actual behavior: The UI looks for a CSS class based on statusName.toLowerCase(). If it doesn't find it, the badge renders as plain text with no border or background.
•	Severity: Low. It’s a visual bug, but it shows that the frontend is too tightly coupled to specific strings from the server.
•	Layer: Frontend. Needs a default CSS class to act as a fallback.
*************************************************************************************************************************************************************
Bug 004: 500 Error on case-insensitive Job ID lookup
•	Title: Searching for a Job ID with incorrect casing causes a 500 Internal Server Error.
•	Steps to reproduce:
1.	Call the specific job endpoint using uppercase: GET /api/jobs/JOB-007.
2.	Observe the server response.
•	Expected behavior: The API should either return the job (if case-insensitive) or return a 404 Not Found.
•	Actual behavior: The server returns a 500 Internal Server Error.
•	Severity: Critical. A simple casing mismatch should never crash an endpoint or return a 500 error.
•	Layer: Backend.
*************************************************************************************************************************************************************
Bug 005: "On Hold" status uses incorrect badge color
•	Title: "On Hold" jobs display with a green badge, making them indistinguishable from "Active" jobs.
•	Steps to reproduce:
1.	Open the dashboard.
2.	Locate a job with the status "On Hold" (e.g., Job-006).
3.	Compare the badge color to an "Active" job.
•	Expected behavior: "On Hold" should have a distinct color (like yellow or orange) to differentiate it from active work.
•	Actual behavior: It renders with the same green badge as "Active" jobs.
•	Severity: Medium. It causes visual confusion and makes the "Status" column less useful for a quick scan.
•	Layer: Frontend. The CSS mapping doesn't account for status names with spaces, or it lacks a specific color for this status
