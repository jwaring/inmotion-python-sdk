from typing import Optional
from urllib.parse import quote

from inmotion.api import InMotionIngest, InMotionSession
from inmotion.models import IngestValidationModel
from inmotion.utils import request_json


class InMotionIngestImpl(InMotionIngest):

    def __init__(self, session: InMotionSession):
        self._session = session
        self._prefix_path = f"{session.base_url}{session.api_path}/ingest"

    def _check(self, path: str, yaml_text: str, error: str) -> IngestValidationModel:
        headers = self._session.build_headers(content=yaml_text)
        headers['Content-Type'] = 'application/yaml'
        return request_json('POST', f"{self._prefix_path}{path}", headers, yaml_text.encode('utf-8'), error,
                             IngestValidationModel)

    def validate_job(self, yaml_text: str) -> IngestValidationModel:
        return self._check('/validate-job', yaml_text, 'Failed to check the ingestion job')

    def validate_mapping(self, yaml_text: str, account_key: Optional[str] = None) -> IngestValidationModel:
        path = '/validate-mapping' if account_key is None else f"/{quote(account_key, safe='')}/validate-mapping"
        return self._check(path, yaml_text, 'Failed to check the ingestion mapping')
