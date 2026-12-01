from django.urls import reverse

from apps.web.tests.base import TestLoginRequiredViewBase


class TestExamplesViews(TestLoginRequiredViewBase):
    def test_examples_home(self):
        self._run_tests(reverse("pegasus_examples:examples_home"))

    def test_object_lifecycle_home(self):
        self._run_tests(reverse("pegasus_employees:object_lifecycle_home"))

    def test_django_object_lifecycle(self):
        self._run_tests(reverse("pegasus_employees:django_object_lifecycle"))

    def test_htmx_object_lifecycle(self):
        self._run_tests(reverse("pegasus_employees:htmx_object_lifecycle"))
