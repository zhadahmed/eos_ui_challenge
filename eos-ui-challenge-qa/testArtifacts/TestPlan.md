- What you intend to test and in what order
- What tooling you're using and why
- What you consider the riskiest areas of this feature
- What you're explicitly _not_ testing, and why

Test Plan: (high level)

Also a Sanity test/Smoke Test of this feature manually would help the tester understand the e2e logic and usecases.
Firstly I would start off looking at the API endpoints and test the backend features given.
Followed by a comprehensive front end plan hitting key areas as opposed granular test with large amounts of data
Using Fast API and Pytest

The front end test will test each specific section on the job status summary page

Test Scope and Order:

1. Api layer: based on the endpoints provided

Jobs 

GET
/api/jobs
Get Jobs

- Verify all jobs return on load, with region and status query parameters
- Test Case insensitivity  

GET
/api/jobs/regions sorted by regions A to Z
Get Regions
- (can load a json sorted assertion to confirm)
- Verify list returns based on sorted data A-Z

GET
/api/jobs/{job_id}
Get Job
- Verify status codes i.e 200, and confirm 404 for invalid
- Verify looking up a specific job by its ID

2. E2E and UI validation

Once API is verified the next plan of action is to use the existing playwright test to identity the dashboard(s)
- Postive Testing (i.e) the happy path
- negative testing and boundry test
- Verify UI and any Console error preload errors
- Verify API and UI data is in in sync
-

Riskiest Areas

- API names in backend and issues with casing 
- How API handles NULL handling in region selection, does the backend and frontend sync in this scanrio
- Filter logic AND/ OR has this logic been implmented correct in the backend i.e Status OR Region vs AND Region
- UI and CSS hardcoded objects for future updates, eveyrthing has to floowing into this list
 Active- green badge
 Planned - blue badge
 Complete - grey badge
 If future status are updated and it does not follow this paradigm the code lose its styling, API will send the data fine and frontend will display it but there will be a UI bug.


Out of scope:

-Unit Testing
-Auth Requirements
-Peformance or load testing
-Cross Browser due to time constraints testing Chrome(also in real world scenario would check the userbase and their usage data on browsers)
