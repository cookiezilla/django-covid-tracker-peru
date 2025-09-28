import requests

def request_get_hospitals():
    regions_backend_url = "http://127.0.0.1:8000/api/icu/hospital"#"https://covid-test-django.covid-test-api.rareparrot.io/api/icu/hospital"
    return requests.get(regions_backend_url)