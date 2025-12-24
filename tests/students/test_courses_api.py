import pytest
import json
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from tests.factories import CourseFactory, StudentFactory


@pytest.fixture
def api_client():
    return APIClient()


@pytest.mark.django_db
def test_retrieve_course(api_client):
    course = CourseFactory()

    url = reverse('course-detail', args=[course.id])
    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert response.data['id'] == course.id
    assert response.data['name'] == course.name


@pytest.mark.django_db
def test_list_courses(api_client):
    courses = CourseFactory.create_batch(3)

    url = reverse('course-list')
    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 3


@pytest.mark.django_db
def test_filter_courses_id(api_client):
    courses = CourseFactory.create_batch(3)
    target_course = courses[1]
    url = reverse('course-list')
    response = api_client.get(url, {'id': target_course.id})

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['id'] == target_course.id


@pytest.mark.django_db
def test_filter_courses_name(api_client):

    course1 = CourseFactory(name='Python Basics')
    course2 = CourseFactory(name='Fullstack Python')
    course3 = CourseFactory(name='Java')

    url = reverse('course-list')
    response = api_client.get(url, {'name': 'Python Basics'})

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['name'] == 'Python Basics'


@pytest.mark.django_db
def test_search_courses_by_name(api_client):
    course1 = CourseFactory(name='Python Basics')
    course2 = CourseFactory(name='Fullstack Python')
    course3 = CourseFactory(name='Java')

    url = reverse('course-list')
    response = api_client.get(url, {'search': 'Python'})

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 2

    course_names = [course['name'] for course in response.data]
    assert 'Python Basics' in course_names
    assert 'Fullstack Python' in course_names
    assert 'Java' not in course_names


@pytest.mark.django_db
def test_create_course(api_client):
    course_data = {
        'name': 'Data Science',
        'description': 'data science description',
    }

    url = reverse('course-list')
    response = api_client.post(url, data=json.dumps(course_data), content_type='application/json')

    assert response.status_code == status.HTTP_201_CREATED
    assert response.data['name'] == course_data['name']


@pytest.mark.django_db
def test_update_course(api_client):
    course = CourseFactory(name='Data Science', description='data science description')

    update_data = {
        'name': 'Data Analyst',
        'description': 'data analyst description',
    }

    url = reverse('course-detail', args=[course.id])
    response = api_client.put(
        url,
        data=json.dumps(update_data),
        content_type='application/json'
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.data['name'] == update_data['name']


@pytest.mark.django_db
def test_delete_course(api_client):
    course = CourseFactory()

    url = reverse('course-detail', args=[course.id])
    response = api_client.delete(url)

    assert response.status_code == status.HTTP_204_NO_CONTENT

