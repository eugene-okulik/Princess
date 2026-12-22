import pytest
import requests
import allure


@pytest.fixture(scope='session')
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
    with allure.step('Create new object'):
        body = {
            "name": "Kolya",
            "data": {"color": "black", "size": "small"}
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.post('http://objapi.course.qa-practice.com/object',
                                 json=body,
                                 headers=headers)
        object_id = response.json()['id']
    yield object_id
    with allure.step('Delete created object'):
        requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')


@allure.feature('Testing new object')
@allure.story('Parametrize test')
@pytest.mark.critical
@pytest.mark.parametrize('name, data',
                         [
                             ("Kolya", {"color": "pink", "size": "big"}),
                             ("Nastya", {"color": "green", "size": "small"}),
                             ("Olya", {"color": "blue", "size": "large"}),
                         ]
                         )
@allure.title('Параметризированный тест')
def test_post_an_object(name, data, session, condition):
    with allure.step('Parametrize test'):
        body = {
            "name": name,
            "data": data,
        }
        headers = {'Content-Type': 'application/json'}
    with allure.step('response'):
        response = requests.post('http://objapi.course.qa-practice.com/object',
                                 json=body,
                                 headers=headers)
    print(response.json())


@allure.feature('Testing new object')
@allure.story('Put test')
@allure.title('Изменение объекта по всем полям')
def test_put_an_object(condition, post_a_new_object):
    with allure.step('Put test'):
        body = {
            "name": "Ivan",
            "data": {"color": "red", "size": "average"}
        }
        headers = {'Content-Type': 'application/json'}
    with allure.step('response'):
        response = requests.put(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}',
                                json=body,
                                headers=headers)
    print(response.json())


@allure.feature('Testing new object')
@allure.story('Patch test')
@allure.title('Частичное изменение объекта')
@pytest.mark.medium
def test_patch_an_object(condition, post_a_new_object):
    with allure.step('Patch test'):
        body = {
            "name": "Petya"
        }
        headers = {'Content-Type': 'application/json'}
    with allure.step('response'):
        response = requests.patch(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}',
                                  json=body,
                                  headers=headers)
    print(response.json())


@allure.feature('Testing new object')
@allure.story('Delete test')
@allure.title('Удаление объекта')
def test_delete_an_object(condition, post_a_new_object):
    with allure.step('Delete test'):
        response = requests.delete(f'http://objapi.course.qa-practice.com/object/{post_a_new_object}')
    print(response.status_code)
