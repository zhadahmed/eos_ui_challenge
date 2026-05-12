import json
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app, raise_server_exceptions=False)

def test_get_all_jobs():
    """- Verify all jobs return on load, with region and status query parameters
"""
    response = client.get("/api/jobs")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json())>0

def test_by_filter_region_status():
    with open("tests/data/regions.json", "r") as x:
        regions= json.load(x)
    regions_list = regions["regions"]
    response = client.get("/api/jobs/regions")
    assert response.status_code == 200
    return_data = response.json()
    assert return_data == regions_list, f"Data did not match {return_data} file {regions_list}"
    
#check with lowercase data
def test_by_filter_region_statusLowerCase():
    with open("tests/data/regions_2.json", "r") as x:
        regions= json.load(x)
    
    regions_list = regions["regions_2"]
    response = client.get("/api/jobs/regions")
    assert response.status_code == 200
    return_data = response.json()
    assert return_data == regions_list, f"Data did not match {return_data} file {regions_list}"

# use job-001 as base case
def test_job_by_id():
    job_id= "job-001"
    response = client.get(f"/api/jobs/{job_id}")
    assert response.status_code == 200

# test case 404 should not send 500 (bug004)
def test_job_by_id_out_of_bounds():
    job_id= "job-999"
    response = client.get(f"/api/jobs/{job_id}")
    assert response.status_code == 404

# test case insenstivity 
def test_job_by_id_negative_case_test():
    job_id= "Job-001"
    response = client.get(f"/api/jobs/{job_id}")
    assert response.status_code != 500