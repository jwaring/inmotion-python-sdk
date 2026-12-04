from urllib.parse import quote

from inmotion.api import InMotionForms, InMotionSession
from inmotion.models import EventFormSummaryModel, FormDetailsModel, FormSummaryModel
from inmotion.utils import request_json, stringify_model


class InMotionFormsImpl(InMotionForms):

    def __init__(self, session: InMotionSession):
        self._session = session
        self._prefix_path = f"{session.base_url}{session.api_path}/form"

    def _call(self, method: str, path: str, account_key: str, error: str, body=None, model=None, many: bool = False):
        data = '' if body is None else stringify_model(body)
        return request_json(method, f"{self._prefix_path}{path}?accountKey={quote(account_key, safe='')}",
                             self._session.build_headers(content=data), data, error, model, many=many)

    def find_forms(self, account_key: str) -> list[FormSummaryModel]:
        return self._call('GET', '', account_key, 'Failed to find forms', model=FormSummaryModel, many=True)

    def create_form(self, account_key: str, form: FormDetailsModel) -> FormDetailsModel:
        return self._call('POST', '', account_key, 'Failed to create the form', form, FormDetailsModel)

    def find_selected_forms(self, account_key: str) -> list[FormSummaryModel]:
        return self._call('GET', '/selected', account_key, 'Failed to find the selected forms',
                          model=FormSummaryModel, many=True)

    def find_form(self, key: str, account_key: str) -> FormDetailsModel:
        return self._call('GET', f"/{key}", account_key, 'Failed to find the form', model=FormDetailsModel)

    def select_form(self, key: str, account_key: str) -> dict:
        return self._call('PUT', f"/{key}/select", account_key, 'Failed to select the form')

    def deselect_form(self, key: str, account_key: str) -> dict:
        return self._call('DELETE', f"/{key}/select", account_key, 'Failed to deselect the form')

    def withdraw_form(self, key: str, account_key: str) -> dict:
        return self._call('POST', f"/{key}/withdraw", account_key, 'Failed to withdraw the form')

    def find_form_submissions(self, key: str, account_key: str) -> list[EventFormSummaryModel]:
        return self._call('GET', f"/{key}/submissions", account_key, 'Failed to list the submissions of the form',
                          model=EventFormSummaryModel, many=True)
