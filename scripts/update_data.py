from sqlalchemy import Column, MetaData, Table, Integer, String, Date
from sqlalchemy import create_engine, select

import requests

db_url = "postgres://covid-main:covid1234@srv-captain--covid-test-pg-db-db.covid-test-api.rareparrot.io:12345/covid-db"

def get_hospitals():
    regions_backend_url = "https://covid-test-django.covid-test-api.rareparrot.io/api/icu/hospital"
    return requests.get(regions_backend_url)

def prepare_data_request(limit, offset):

    fields = "FECHA_CORTE,NOMBRE,CODIGO,CAMAS_ZC_OCUPADOS,CAMAS_ZC_DISPONIBLES,CAMAS_ZNC_OCUPADOS,CAMAS_ZNC_DISPONIBLE"
    date = "20210126"

    params = {
        "resource_id": "0badb458-b44f-49ad-bd32-51acaaee7a05",
        "filters[FECHA_CORTE]": date,
        "fields": fields,
        "limit": limit,
        "offset": offset,
    }

    url = "http://datos.susalud.gob.pe/api/action/datastore/search.json"

    return requests.get(url, params=params)


def run_update():
    limit = 100
    offset = 0
    offset_count = 0
    continue_requests = True
    can_update_backend = False

    data_list = []

    while continue_requests:
        offset = offset_count * limit
        r = prepare_data_request(limit, offset)

        if r.status_code == 200:
            json = r.json()
            records = json['result']['records']

            if len(records) == 0:
                continue_requests = False
                can_update_backend = True
            else:
                for record in records:
                    data_list.append(record)

                offset_count = offset_count + 1
        else:
            continue_requests = False
            print("Failed request")

    if can_update_backend and len(data_list) > 0:
        execute_db_update(data_list)


def execute_db_update(data_list):

    hospitals = get_hospitals().json()

    engine = create_engine(
        db_url,
        echo=True
    )

    conn = engine.connect()
    metadata = MetaData()
    hospital_data = Table('ICU_hospitaldata', metadata,
                              Column('registry_date', Date),
                              Column('cz_available', Integer),
                              Column('cz_used', Integer),
                              Column('ncz_available', Integer),
                              Column('ncz_used', Integer),
                              Column('ncz_used', Integer),
                              Column('hospital_id', Integer)
                          )

    for item in data_list:

        year = item['FECHA_CORTE'][0:4]
        month = item['FECHA_CORTE'][4:6]
        day = item['FECHA_CORTE'][6:8]
        formatted_date = year + "-" + month + "-" + day

        cz_available = int(item['CAMAS_ZC_DISPONIBLES'])
        cz_used = int(item['CAMAS_ZC_OCUPADOS'])

        ncz_available = int(item['CAMAS_ZNC_DISPONIBLE'])
        ncz_used = int(item['CAMAS_ZNC_OCUPADOS'])

        code = int(item['CODIGO'])
        hospital_index = None
        for i, hospital in enumerate(hospitals):
            if code == hospital['code']:
                hospital_index = i
                break

        if code is not None and hospital_index is not None:
            ins = hospital_data.insert().values(registry_date=formatted_date,
                                                cz_available=cz_available,
                                                cz_used=cz_used,
                                                ncz_available=ncz_available,
                                                ncz_used=ncz_used,
                                                hospital_id=hospitals[hospital_index]['id'])

            conn.execute(ins)
        elif hospital_index is None:
            print("Hospital with code: " + code + " is not in the list")

run_update()
