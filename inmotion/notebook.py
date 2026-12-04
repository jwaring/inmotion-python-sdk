from typing import Optional
from urllib.parse import quote

from inmotion.api import InMotionNotebook, InMotionSession
from inmotion.models import (
    FolioDetailsModel,
    FolioSummaryModel,
    NotebookAddModel,
    NotebookBucketModel,
    NotebookCountsModel,
    NotebookCreateModel,
    NotebookEntryModel,
    NotebookFilterModel,
    NotebookInCountsModel,
    NotebookInFilterModel,
    NotebookNoteModel,
    NotebookRenameModel,
)
from inmotion.utils import request_json, stringify_model


class InMotionNotebookImpl(InMotionNotebook):

    def __init__(self, session: InMotionSession):
        self._session = session
        self._prefix_path = f"{session.base_url}{session.api_path}/notebook"

    def _call(self, method: str, path: str, error: str, body=None, model=None, many: bool = False):
        data = '' if body is None else stringify_model(body)
        return request_json(method, f"{self._prefix_path}{path}", self._session.build_headers(content=data), data,
                             error, model, many=many)

    def find_entries(self, request: NotebookFilterModel) -> list[NotebookEntryModel]:
        return self._call('POST', '/entries', 'Failed to list the notebook', request, NotebookEntryModel, many=True)

    def find_counts(self, request: NotebookCountsModel) -> list[NotebookBucketModel]:
        return self._call('POST', '/counts', 'Failed to count the notebook', request, NotebookBucketModel, many=True)

    def find_default_notebook(self, account_key: str) -> FolioDetailsModel:
        return self._call('GET', f"/default/{quote(account_key, safe='')}", 'Failed to find the default notebook',
                          model=FolioDetailsModel)

    def find_notebooks(self, account_key: str) -> list[FolioSummaryModel]:
        return self._call('GET', f"/list/{quote(account_key, safe='')}", 'Failed to list notebooks',
                          model=FolioSummaryModel, many=True)

    def create_notebook(self, account_key: str, notebook: NotebookCreateModel) -> FolioDetailsModel:
        return self._call('POST', f"/create/{quote(account_key, safe='')}", 'Failed to create the notebook', notebook,
                          FolioDetailsModel)

    def find_notebooks_holding(self, account_key: str, event_key: str) -> list[FolioSummaryModel]:
        return self._call('GET', f"/holding/{quote(account_key, safe='')}/{quote(event_key, safe='')}",
                          'Failed to find the notebooks that hold the event', model=FolioSummaryModel, many=True)

    def find_notebook_entries(self, key: str, request: NotebookInFilterModel) -> list[NotebookEntryModel]:
        return self._call('POST', f"/{key}/entries", 'Failed to list the entries of the notebook', request,
                          NotebookEntryModel, many=True)

    def find_notebook_counts(self, key: str, request: NotebookInCountsModel) -> list[NotebookBucketModel]:
        return self._call('POST', f"/{key}/counts", 'Failed to count the entries of the notebook', request,
                          NotebookBucketModel, many=True)

    def add_to_notebook(self, key: str, request: NotebookAddModel) -> dict:
        return self._call('POST', f"/{key}/add", 'Failed to put the entry in the notebook', request)

    def set_notebook_note(self, key: str, request: NotebookNoteModel) -> dict:
        return self._call('POST', f"/{key}/note", 'Failed to set the note on the notebook entry', request)

    def rename_notebook(self, key: str, request: NotebookRenameModel) -> FolioDetailsModel:
        return self._call('POST', f"/{key}/rename", 'Failed to rename the notebook', request, FolioDetailsModel)
