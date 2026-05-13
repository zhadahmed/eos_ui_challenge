**Test Plan: (high level)**
- What you intend to test and in what order
- What tooling are you using and why
- What do you consider the riskiest areas of this feature
- What you're explicitly _not_ testing, and why


Also, a Sanity test/Smoke Test of this feature manually would help the tester understand the e2e logic and use cases.
Firstly I would start off by looking at the API endpoints and testing the backend features given.
Followed by a comprehensive front-end plan hitting key areas as opposed to granular tests with large amounts of data
Using Fast API and Pytest

The front-end test will test each specific section on the job status summary page

**Test Scope and Order:**

**1. Api layer: based on the endpoints provided**

Jobs 

GET
/api/jobs
Get Jobs

- Verify all jobs return on load, with region and status query parameters
- Test Case insensitivity  

GET
/api/jobs/regions sorted by regions A to Z
Get Regions
- (can load a JSON sorted assertion to confirm)
- Verify list returns based on sorted data A-Z

GET
/api/jobs/{job_id}
Get Job
- Verify status codes, i.e., 200, and confirm 404 for invalid
- Verify looking up a specific job by its ID

**2. E2E and UI validation**

Once the API is verified, the next plan of action is to use the existing playwright test to identify the dashboard(s)
- Positive Testing (i.e, the happy path
- negative testing and boundary test
- Verify UI and any console errors, preload errors
- Verify API and UI data are in sync
-

**Riskiest Areas**

- API names in backend and issues with casing 
- How the API handle NULL handling in region selection? Do the backend and frontend sync in this scenario
- Filter logic AND/ OR has this logic been implmented correct in the backend i.e Status OR Region vs AND Region
- UI and CSS hardcoded objects for future updates, eveyrthing has to follow into this list
 Active- green badge
 Planned - blue badge
 Complete - grey badge
 If future statuses are updated and it does not follow this paradigm, the code lose its styling, API will send the data fine and frontend will display it but there will be a UI bug.


**Out of scope:**

- Unit Testing
- Auth Requirements
- Performance or load testing
- Cross Browser due to time constraints testing Chrome(also in real world scenario would check the userbase and their usage data on browsers)
