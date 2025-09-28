import requests
import json

backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/icu/hospital/create/multiple/"
#backend_url = "http://127.0.0.1:8000/api/icu/hospital/create/multiple/"

#Get requests

def request_get_hospitals():
    regions_backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/icu/hospital"
    return requests.get(regions_backend_url)

def get_regions_provinces():
    regions_backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/general/region"
    return requests.get(regions_backend_url)

def prepare_hospitals_request(limit, offset):

    fields = "NOMBRE,REGION,PROVINCIA,INSTITUCION,ZONA_COVID,CODIGO"
    group_by = "NOMBRE,REGION,PROVINCIA"
    date = "20210125"

    params = {
        "resource_id": "0badb458-b44f-49ad-bd32-51acaaee7a05",
        "filters[FECHA_CORTE]": date,
        "fields": fields,
        "limit": limit,
        "offset": offset,
        "group_by": group_by
    }

    url = "http://datos.susalud.gob.pe/api/action/datastore/search.json"

    return requests.get(url, params=params)


def get_hospital_region_province_id(item, regions):

    region_index = -1
    province_index = -1

    for i, region in enumerate(regions):
        if region['name'] == item['REGION']:
            region_index = i
            break

    if region_index >= 0:
        for i, province in enumerate(regions[region_index]['province']):
            if province['name'] == item['PROVINCIA']:
                province_index = i
                break
    else:
        return None

    selected_region = regions[region_index]

    return {
        "region": selected_region['id'],
        "province": selected_region['province'][province_index]['id']
    }


#Updates

def update_backend(hospital_list):

    regions = get_regions_provinces().json()
    mapped_hospital_list = []

    #print(hospital_list)

    for item in hospital_list:
        region = get_hospital_region_province_id(item, regions)
        mapped_hospital_list.append({
            "name": item['NOMBRE'],
            "code": item['CODIGO'],
            "type": item['INSTITUCION'],
            "region": region['region'],
            "province": region['province']
        })

    #print(mapped_hospital_list)

    headers = {'Content-Type': 'application/json'}
    r = requests.post(backend_url, headers=headers, json=mapped_hospital_list)
    print(r.status_code)


def refresh_hospitals():
    stored_hospitals = request_get_hospitals().json()
    current_hospitals = get_and_prepare_hospitals()

    new_hospitals = []

    for hospital in current_hospitals:
        add_to_list = True

        for stored_hospital in stored_hospitals:
            if int(hospital['CODIGO']) == int(stored_hospital['code']):
                add_to_list = False
                break

        if add_to_list:
            new_hospitals.append(hospital)

    if len(new_hospitals) > 0:
        print(new_hospitals)
        print(len(new_hospitals))
        update_backend(new_hospitals)


def get_and_prepare_hospitals():

    limit = 100
    offset = 0
    offset_count = 0
    continue_requests = True
    can_update_backend = False

    hospital_list = []

    while continue_requests:
        offset = offset_count * limit
        r = prepare_hospitals_request(limit, offset)

        if r.status_code == 200:
            json = r.json()
            records = json['result']['records']

            # print(records)

            if len(records) == 0:
                continue_requests = False
            else:
                for record in records:
                    if record not in hospital_list:
                        hospital_list.append(record)

                offset_count = offset_count + 1
                # #remove
                # continue_requests = False
                # can_update_backend = True
        else:
            continue_requests = False
            print("Failed request")
            return None

    return hospital_list


def run_update():

    hospital_list = get_and_prepare_hospitals()

    if hospital_list is not None and len(hospital_list) > 0:
        update_backend(hospital_list)


refresh_hospitals()