import requests

backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/general/region/create/multiple"

def prepare_region_request(limit, offset):

    fields = "REGION"
    date = "20210125"

    params = {
        "resource_id": "0badb458-b44f-49ad-bd32-51acaaee7a05",
        "filters[FECHA_CORTE]": date,
        "fields": fields,
        "limit": limit,
        "offset": offset,
        "group_by": fields
    }

    url = "http://datos.susalud.gob.pe/api/action/datastore/search.json"

    return requests.get(url, params=params)

def update_backend(region_list):

    mapped_region_list = []

    for region in region_list:
        mapped_region_list.append({"name": region})

    headers = {'Content-Type': 'application/json'}
    r = requests.post(backend_url, headers=headers, json=mapped_region_list)
    print(r.status_code)

def run_update():

    limit = 100
    offset = 0
    offset_count = 0
    continue_requests = True
    can_update_backend = False

    region_list = []

    while continue_requests:
        offset = offset_count * limit
        r = prepare_region_request(limit, offset)
        print(r.url)

        if r.status_code == 200:
            json = r.json()
            records = json['result']['records']

            if len(records) == 0:
                continue_requests = False
                can_update_backend = True
            else:
                for record in records:
                    if ('REGION' in record) and (record['REGION'] not in region_list):
                        region_list.append(record['REGION'])

                offset_count = offset_count + 1

        else:
            continue_requests = False
            print("Failed request")

    if can_update_backend and len(region_list) > 0:
        update_backend(region_list)

run_update()
