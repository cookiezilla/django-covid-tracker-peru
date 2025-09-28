import requests

backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/general/provinces/create/multiple/"


def get_regions():
    regions_backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/general/region/list-create/"
    return requests.get(regions_backend_url)

def prepare_province_request(limit, offset):

    fields = "REGION,PROVINCIA"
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


def get_region_id(name, regions):
    selected_region = list(filter(lambda region: region['name'] == name, regions))
    if len(selected_region) > 0:
        return selected_region[0]['id']
    else:
        return None

def update_backend(province_list):

    regions = get_regions().json()
    mapped_region_list = []

    for item in province_list:
        region_id = get_region_id(item['REGION'], regions)
        mapped_region_list.append(
            {
                "name": item['PROVINCIA'],
                "region": region_id
            }
        )

    headers = {'Content-Type': 'application/json'}
    r = requests.post(backend_url, headers=headers, json=mapped_region_list)
    print(r.status_code)


def run_update():

    limit = 100
    offset = 0
    offset_count = 0
    continue_requests = True
    can_update_backend = False

    province_list = []

    while continue_requests:
        offset = offset_count * limit
        r = prepare_province_request(limit, offset)

        if r.status_code == 200:
            json = r.json()
            records = json['result']['records']

            print("result = 200")

            if len(records) == 0:
               continue_requests = False
               can_update_backend = True
            else:
                for record in records:
                    if ('REGION' in record) and ('PROVINCIA' in record):
                        if record not in province_list:
                            province_list.append(record)

                offset_count = offset_count + 1
        else:
            continue_requests = False
            print("Failed request")

    if can_update_backend and len(province_list) > 0:
        update_backend(province_list)

run_update()
