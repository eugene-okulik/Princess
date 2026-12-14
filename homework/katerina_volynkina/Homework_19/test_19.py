import pytest
import requests


@pytest.fixture(scope ='session')
def session():
    print('Start testing')
    yield
    print('End testing')


@pytest.fixture()
def condition():
    print('Before test')
    yield
    print('After test')


@pytest.fixture()
def post_a_new_object():
    body = {
        "name": "Kolya",
        "data": {"color": "black", "size": "small"}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post('http://objapi.course.qa-practice.com/object',
                             json=body,
                             headers=headers)
    yield response.json()['id']
    response = requests.delete(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}')



@pytest.mark.critical
@pytest.mark.parametrize('name, data',
                         [
                             ("Kolya", {"color": "pink", "size": "big"}),
                             ("Nastya", {"color": "green", "size": "small"}),
                             ("Olya", {"color": "blue", "size": "large"}),
                         ]
                         )


def test_post_an_object(name, data, session, condition):
    body = {
        "name": name,
        "data": data,
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.post('http://objapi.course.qa-practice.com/object',
                             json=body,
                             headers=headers)
    print(response.json())


def test_put_an_object(condition, post_a_new_object):
    body = {
        "name": "Ivan",
        "data": {"color": "red", "size": "average"}
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}',
                            json=body,
                            headers=headers)
    print(response.json())


@pytest.mark.medium
def test_patch_an_object(condition, post_a_new_object):
    body = {
        "name": "Petya"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}',
                              json=body,
                              headers=headers)
    print(response.json())


def test_delete_an_object(condition, post_a_new_object):
    response = requests.delete(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}')
    print(response.status_code)
