from typing import Any, Optional
from urllib.parse import quote

from inmotion.api import InMotionAssets, InMotionSession
from inmotion.models import (
    AssetAtModel,
    AssetDataModel,
    AssetLoadModel,
    AssetModel,
    AssetRequestModel,
    AssetTagModel,
    AssetTagRequestModel,
    AssetTypeModel,
)
from inmotion.utils import request_json, request_raw, stringify, stringify_model


def _query(**params) -> str:
    pairs = [f"{key}={quote(str(value), safe='')}" for key, value in params.items() if value is not None]
    return f"?{'&'.join(pairs)}" if pairs else ''


class InMotionAssetsImpl(InMotionAssets):

    def __init__(self, session: InMotionSession):
        self._session = session
        self._prefix_path = f"{session.base_url}{session.api_path}/asset"

    def _call(self, method: str, path: str, error: str, body=None, model=None, many: bool = False, **query):
        data = '' if body is None else stringify_model(body)
        return request_json(method, f"{self._prefix_path}{path}{_query(**query)}",
                             self._session.build_headers(content=data), data, error, model, many=many)

    def find_asset_types(self, account_key: str) -> list[AssetTypeModel]:
        return self._call('GET', '/type', 'Failed to list asset types', model=AssetTypeModel, many=True,
                          accountKey=account_key)

    def save_asset_type(self, account_key: str, asset_type: dict[str, Any]) -> AssetTypeModel:
        data = stringify(asset_type)
        return request_json('POST', f"{self._prefix_path}/type{_query(accountKey=account_key)}",
                             self._session.build_headers(content=data), data, 'Failed to save the asset type',
                             AssetTypeModel)

    def delete_asset_type(self, key: str, account_key: str) -> dict:
        return self._call('DELETE', f"/type/{key}", 'Failed to delete the asset type', accountKey=account_key)

    def find_assets(self, account_key: str, type_key: Optional[str] = None) -> list[AssetModel]:
        return self._call('GET', '', 'Failed to list assets', model=AssetModel, many=True,
                          accountKey=account_key, typeKey=type_key)

    def create_asset(self, account_key: str, asset: AssetRequestModel) -> AssetModel:
        return self._call('POST', '', 'Failed to create the asset', asset, AssetModel, accountKey=account_key)

    def find_asset(self, key: str, account_key: str) -> AssetModel:
        return self._call('GET', f"/{key}", 'Failed to find the asset', model=AssetModel, accountKey=account_key)

    def update_asset(self, key: str, account_key: str, asset: AssetRequestModel) -> AssetModel:
        return self._call('PUT', f"/{key}", 'Failed to change the asset', asset, AssetModel, accountKey=account_key)

    def delete_asset(self, key: str, account_key: str) -> dict:
        return self._call('DELETE', f"/{key}", 'Failed to delete the asset', accountKey=account_key)

    def find_asset_tags(self, key: str, account_key: str) -> list[AssetTagModel]:
        return self._call('GET', f"/{key}/tag", 'Failed to list the tags of the asset', model=AssetTagModel, many=True,
                          accountKey=account_key)

    def add_asset_tag(self, key: str, account_key: str, tag: AssetTagRequestModel) -> AssetTagModel:
        return self._call('POST', f"/{key}/tag", 'Failed to tie the asset', tag, AssetTagModel, accountKey=account_key)

    def delete_asset_tag(self, key: str, tag_id: int, account_key: str) -> dict:
        return self._call('DELETE', f"/{key}/tag/{tag_id}", 'Failed to remove the tag of the asset',
                          accountKey=account_key)

    def find_assets_at(self, account_key: str, target_kind: str, target_key: str, time_from: str,
                       time_to: str) -> list[AssetAtModel]:
        return self._call('GET', '/at', 'Failed to find the assets for the data', model=AssetAtModel, many=True,
                          accountKey=account_key, targetKind=target_kind, targetKey=target_key,
                          **{'from': time_from, 'to': time_to})

    def find_asset_data(self, account_key: str, sdt: str, asset_key: Optional[str] = None,
                        time_from: Optional[str] = None, time_to: Optional[str] = None) -> list[AssetDataModel]:
        return self._call('GET', '/data', 'Failed to find the data of the assets', model=AssetDataModel, many=True,
                          accountKey=account_key, sdt=sdt, assetKey=asset_key, **{'from': time_from, 'to': time_to})

    def export_assets(self, account_key: str) -> str:
        data = request_raw('GET', f"{self._prefix_path}/export{_query(accountKey=account_key)}",
                           self._session.build_headers(content=''), '', 'Failed to export the asset register')
        return data.decode('utf-8')

    def load_assets(self, account_key: str, yaml_text: str) -> AssetLoadModel:
        headers = self._session.build_headers(content=yaml_text)
        headers['Content-Type'] = 'application/yaml'
        return request_json('POST', f"{self._prefix_path}/load{_query(accountKey=account_key)}", headers,
                             yaml_text.encode('utf-8'), 'Failed to load the asset register', AssetLoadModel)
