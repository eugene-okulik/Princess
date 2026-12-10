import requests



def post_a_new_object():
    body = {
        "name": "Kolya",
        "data": {"color": "black", "size": "small"}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post('http://objapi.course.qa-practice.com/object',
                             json=body,
                             headers=headers)
    return response.json()['id']


def post_an_object():
    body = {
        "name": "Vasya",
        "data": {"color": "white", "size": "big"}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post('http://objapi.course.qa-practice.com/object',
                             json=body,
                             headers=headers)
    print(response.json())


post_an_object()


def put_an_object():
    object_id = post_a_new_object()
    body = {
        "name": "Ivan",
        "data": {"color": "red", "size": "average"}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f'http://objapi.course.qa-practice.com/object/{object_id}',
                                json=body,
                                headers=headers)
    print(response.json())


put_an_object()


def patch_an_object():
    object_id = post_a_new_object()
    body = {
        "name": "Petya"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(f'http://objapi.course.qa-practice.com/object/{object_id}',
                                  json=body,
                                  headers=headers)
    print(response.json())


patch_an_object()


def delete_an_object():
    object_id = post_a_new_object()
    response = requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')
    print(response.status_code)

delete_an_object()
