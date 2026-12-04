from dataclasses import asdict
from datetime import datetime
from typing import Optional

from inmotion.api import InMotionSession, InMotionActivities
from inmotion.models import (
    RegionSearchFilterModel,
    RegionSearchResultModel,
    ActivitiesModel,
    ActivityAnalyticsRequestModel,
    ActivityAnalyticsResultModel,
    ActivityBatchCommandsModel,
    ActivityBatchResultModel,
    ActivitySearchFilterModel,
    ActivityTrackMetricsResultModel,
    ActivityUpdateResponseModel,
    ActivityVariableStatsResultModel,
    CreateSiteActivityModel,
    CreateTrackActivityModel,
    LastActivitiesModel,
    MasterDataModel,
    ModelFieldGroupModel,
    QCConfigModel,
    SetModelFieldValueRequestModel,
    SiteActivityModel,
    SiteRecordsModel,
    TrackActivityModel,
    TrackRecordsModel,
    UpdateSiteActivityModel,
    UpdateTrackActivityModel,
    ActivityVariableScreenRequestModel,
    ActivityVariableScreenResultModel,
)
from inmotion.utils import request_json, request_raw, stringify, stringify_model


def _query(**params) -> str:
    """A query string of the parameters that are set, or none."""
    given = {k: v for k, v in params.items() if v is not None}
    return '?' + '&'.join(f'{k}={v}' for k, v in given.items()) if given else ''


def _units_query(units: Optional[str]) -> str:
    return _query(units=units)


class InMotionActivitiesImpl(InMotionActivities):

    def __init__(self, session: InMotionSession):
        self._session = session
        self._prefix_path = f"{session.base_url}{session.api_path}"

    def find_activities(self, act_filter: ActivitySearchFilterModel) -> ActivitiesModel:
        filter_data = stringify(act_filter)
        postfix_path = f"activities/{self._session.account}"
        return request_json('POST', f"{self._prefix_path}/{postfix_path}",
                             self._session.build_headers(content=filter_data),
                             filter_data,
                             'Failed to retrieve activities',
                             ActivitiesModel)

    def search_tracks_by_region(self, region: RegionSearchFilterModel) -> RegionSearchResultModel:
        data = stringify_model(region)
        return request_json('POST', f"{self._prefix_path}/activities/{self._session.account}/search/region",
                             self._session.build_headers(content=data),
                             data,
                             'Failed to search tracks by region',
                             RegionSearchResultModel)

    def find_activities_within_time_range(self, act_filter: ActivitySearchFilterModel, start: datetime, finish: datetime) -> ActivitiesModel:
        start_millis = int(start.timestamp() * 1000)
        finish_millis = int(finish.timestamp() * 1000)
        postfix_path = f"activities/{self._session.account}/{start_millis}/{finish_millis}"
        return request_json('GET', f"{self._prefix_path}/{postfix_path}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve activities',
                             ActivitiesModel)

    def find_latest_activity_stats(self, since: datetime, lite: bool = False) -> LastActivitiesModel:
        since_millis = int(since.timestamp() * 1000)
        postfix_path = f"activities/latest/{self._session.account}/{since_millis}{'?detail=lite' if lite else ''}"
        return request_json('GET', f"{self._prefix_path}/{postfix_path}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to load latest activities',
                             LastActivitiesModel)

    def find_latest_activity_stats_by_type(self, since: datetime, coord_conv: str, lite: bool = False) -> LastActivitiesModel:
        since_millis = int(since.timestamp() * 1000)
        postfix_path = f"activities/latest/{self._session.account}/{since_millis}/{coord_conv}{'?detail=lite' if lite else ''}"
        return request_json('GET', f"{self._prefix_path}/{postfix_path}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to load latest activities',
                             LastActivitiesModel)

    def find_activity_master_data(self) -> MasterDataModel:
        return request_json('GET', f"{self._prefix_path}/activity/master-data",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve activity master data',
                             MasterDataModel)

    def find_activity_analytics(self, request: ActivityAnalyticsRequestModel) -> ActivityAnalyticsResultModel:
        request_data = stringify(request)
        return request_json('POST', f"{self._prefix_path}/activities/analytics",
                             self._session.build_headers(content=request_data),
                             request_data,
                             'Failed to retrieve activity analytics',
                             ActivityAnalyticsResultModel)

    def find_activity_track_metrics(self, request: ActivityAnalyticsRequestModel) -> ActivityTrackMetricsResultModel:
        request_data = stringify(request)
        return request_json('POST', f"{self._prefix_path}/activities/analytics/track-metrics",
                             self._session.build_headers(content=request_data),
                             request_data,
                             'Failed to retrieve activity track metrics',
                             ActivityTrackMetricsResultModel)

    def find_activity_variable_stats(self, request: ActivityAnalyticsRequestModel) -> ActivityVariableStatsResultModel:
        request_data = stringify(request)
        return request_json('POST', f"{self._prefix_path}/activities/analytics/variable-stats",
                             self._session.build_headers(content=request_data),
                             request_data,
                             'Failed to retrieve activity variable stats',
                             ActivityVariableStatsResultModel)

    def batch_record_update(self, commands: ActivityBatchCommandsModel) -> list[ActivityBatchResultModel]:
        commands_data = stringify(commands)
        return request_json('POST', f"{self._prefix_path}/activities/batch",
                             self._session.build_headers(content=commands_data),
                             commands_data,
                             'Failed to apply batch record update',
                             ActivityBatchResultModel, many=True)

    def create_track_activity(self, ctam: CreateTrackActivityModel) -> ActivityUpdateResponseModel:
        body = {
            "recordInterval": ctam.recordInterval,
            "activity": asdict(ctam.activity)
        }
        if ctam.uploadState is not None:
            body["uploadState"] = ctam.uploadState
        site_data = stringify(body)
        return request_json('POST', f"{self._prefix_path}/activity/track",
                             self._session.build_headers(content=site_data),
                             site_data,
                             'Failed to create track activity',
                             ActivityUpdateResponseModel)

    def update_track_activity(self, track_key: str, utam: UpdateTrackActivityModel) -> ActivityUpdateResponseModel:
        track_data = stringify({
            "activity": asdict(utam.activity)
        })
        return request_json('POST', f"{self._prefix_path}/activity/track/{track_key}",
                             self._session.build_headers(content=track_data),
                             track_data,
                             'Failed to update track activity',
                             ActivityUpdateResponseModel)

    def find_track_activity(self, track_key: str) -> TrackActivityModel:
        return request_json('GET', f"{self._prefix_path}/activity/track/{track_key}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve track activity',
                             TrackActivityModel)

    def delete_track_activity(self, track_key: str) -> None:
        request_raw('DELETE', f"{self._prefix_path}/activity/track/{track_key}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to delete track activity')

    def finish_track_activity(self, track_key: str) -> None:
        request_raw('PUT', f"{self._prefix_path}/activity/track/finish/{track_key}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to finish track activity')

    def unlock_track_activity(self, track_key: str) -> None:
        request_json('PUT', f"{self._prefix_path}/activity/track/unlock/{track_key}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to unlock track activity')

    def get_track_records(self, track_key: str, start_time: Optional[datetime], end_time: Optional[datetime],
                          units: Optional[str] = None) -> TrackRecordsModel:
        start_millis = int(start_time.timestamp() * 1000) if start_time else 0
        end_millis = int(end_time.timestamp() * 1000) if end_time else 0
        return request_json('GET', f"{self._prefix_path}/activity/track/records/{track_key}/{start_millis}/{end_millis}{_units_query(units)}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve track records',
                             TrackRecordsModel)

    def find_all_track_records(self, track_key: str, after: Optional[datetime] = None,
                               units: Optional[str] = None) -> TrackRecordsModel:
        """ All the records of a track, or those after a time. `units='base'` returns them in the units they are stored
        in, not the display units of the user's unit system; the units are named in the response metadata. """
        query = _query(after=int(after.timestamp() * 1000) if after else None, units=units)
        return request_json('GET', f"{self._prefix_path}/activity/track/records/{track_key}{query}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve track records',
                             TrackRecordsModel)

    def publish_track_records(self, track_key: str, records: dict) -> ActivityUpdateResponseModel:
        """ Publish a set of site records to inmotion """
        record_data = stringify(records)
        return request_json('POST', f"{self._prefix_path}/activity/track/records/{track_key}",
                             self._session.build_headers(content=record_data),
                             record_data,
                             'Failed to publish track records',
                             ActivityUpdateResponseModel)

    def download_track_records(self, track_key: str, file_format: str) -> bytes:
        return request_raw('GET', f"{self._prefix_path}/activity/track/download/{track_key}/{file_format}",
                            self._session.build_headers(content=''),
                            '',
                            'Failed to download track records')

    def share_track_activity(self, track_key: str, kind: str) -> None:
        request_json('POST', f"{self._prefix_path}/activity/track/share/{track_key}/{kind}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to share track activity')

    def unshare_track_activity(self, track_key: str, kind: str) -> None:
        request_json('PUT', f"{self._prefix_path}/activity/track/unshare/{track_key}/{kind}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to unshare track activity')

    def find_shared_track_activity(self, track_key: str) -> TrackActivityModel:
        return request_json('GET', f"{self._prefix_path}/activity/track/shared/{track_key}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve shared track activity',
                             TrackActivityModel)

    def find_all_shared_track_records(self, track_key: str) -> TrackRecordsModel:
        return request_json('GET', f"{self._prefix_path}/activity/track/shared/records/{track_key}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve shared track records',
                             TrackRecordsModel)

    def convert_track_to_route(self, track_key: str, name: Optional[str] = None) -> str:
        body_data = stringify({"name": name} if name is not None else {})
        result = request_json('POST', f"{self._prefix_path}/activity/track/convert-to-route/{track_key}",
                               self._session.build_headers(content=body_data),
                               body_data,
                               'Failed to convert track activity to route')
        return result['key']

    def preview_track_records(self, track_key: str, qc_config: QCConfigModel) -> dict:
        qc_data = stringify(qc_config)
        return request_json('POST', f"{self._prefix_path}/activity/track/records/{track_key}/preview",
                             self._session.build_headers(content=qc_data),
                             qc_data,
                             'Failed to preview track records')

    def preview_track_records_within_range(self, track_key: str, start_time: datetime, end_time: datetime, qc_config: QCConfigModel) -> dict:
        start_millis = int(start_time.timestamp() * 1000)
        end_millis = int(end_time.timestamp() * 1000)
        qc_data = stringify(qc_config)
        return request_json('POST', f"{self._prefix_path}/activity/track/records/{track_key}/preview/{start_millis}/{end_millis}",
                             self._session.build_headers(content=qc_data),
                             qc_data,
                             'Failed to preview track records within range')

    def find_track_model_field_groups(self, track_key: str) -> list[ModelFieldGroupModel]:
        return request_json('GET', f"{self._prefix_path}/activity/track/{track_key}/model-fields",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to find track model field groups',
                             ModelFieldGroupModel, many=True)

    def set_track_model_field_value(self, track_key: str, request: SetModelFieldValueRequestModel) -> list[ModelFieldGroupModel]:
        request_data = stringify(request)
        return request_json('PUT', f"{self._prefix_path}/activity/track/{track_key}/model-fields",
                             self._session.build_headers(content=request_data),
                             request_data,
                             'Failed to set track model field value',
                             ModelFieldGroupModel, many=True)

    def create_site_activity(self, csam: CreateSiteActivityModel) -> ActivityUpdateResponseModel:
        site_data = stringify({
            "activity": asdict(csam.activity),
            "location": asdict(csam.location),
            "recordInterval": csam.recordInterval
        })
        return request_json('POST', f"{self._prefix_path}/activity/site",
                             self._session.build_headers(content=site_data),
                             site_data,
                             'Failed to create site activity',
                             ActivityUpdateResponseModel)

    def update_site_activity(self, site_key: str, usam: UpdateSiteActivityModel) -> ActivityUpdateResponseModel:
        site_data = stringify({
            "location": asdict(usam.location),
            "activity": asdict(usam.activity)
        })
        return request_json('POST', f"{self._prefix_path}/activity/site/{site_key}",
                             self._session.build_headers(content=site_data),
                             site_data,
                             'Failed to update site activity',
                             ActivityUpdateResponseModel)

    def find_site_activity(self, site_key: str) -> SiteActivityModel:
        return request_json('GET', f"{self._prefix_path}/activity/site/{site_key}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve site activity',
                             SiteActivityModel)

    def delete_site_activity(self, site_key: str) -> None:
        request_raw('DELETE', f"{self._prefix_path}/activity/site/{site_key}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to delete site activity')

    def unlock_site_activity(self, site_key: str) -> None:
        request_json('PUT', f"{self._prefix_path}/activity/site/unlock/{site_key}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to unlock site activity')

    def get_site_records(self, site_key: str, start_time: Optional[datetime], end_time: Optional[datetime],
                         units: Optional[str] = None) -> SiteRecordsModel:
        start_millis = int(start_time.timestamp() * 1000) if start_time else 0
        end_millis = int(end_time.timestamp() * 1000) if end_time else 0
        return request_json('GET', f"{self._prefix_path}/activity/site/records/{site_key}/{start_millis}/{end_millis}{_units_query(units)}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve site records',
                             SiteRecordsModel)

    def find_all_site_records(self, site_key: str, after: Optional[datetime] = None,
                              units: Optional[str] = None) -> SiteRecordsModel:
        """ All the records of a site, or those after a time. `units='base'` returns them in the units they are stored
        in, not the display units of the user's unit system; the units are named in the response metadata. """
        query = _query(after=int(after.timestamp() * 1000) if after else None, units=units)
        return request_json('GET', f"{self._prefix_path}/activity/site/records/{site_key}{query}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve site records',
                             SiteRecordsModel)

    def publish_site_records(self, site_key: str, records: dict) -> ActivityUpdateResponseModel:
        """ Publish a set of site records to inmotion """
        record_data = stringify(records)
        return request_json('POST', f"{self._prefix_path}/activity/site/records/{site_key}",
                             self._session.build_headers(content=record_data),
                             record_data,
                             'Failed to publish site records',
                             ActivityUpdateResponseModel)

    def download_site_records(self, site_key: str, file_format: str) -> bytes:
        return request_raw('GET', f"{self._prefix_path}/activity/site/download/{site_key}/{file_format}",
                            self._session.build_headers(content=''),
                            '',
                            'Failed to download site records')

    def share_site_activity(self, site_key: str, kind: str) -> None:
        request_json('POST', f"{self._prefix_path}/activity/site/share/{site_key}/{kind}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to share site activity')

    def unshare_site_activity(self, site_key: str, kind: str) -> None:
        request_json('PUT', f"{self._prefix_path}/activity/site/unshare/{site_key}/{kind}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to unshare site activity')

    def find_shared_site_activity(self, site_key: str) -> SiteActivityModel:
        return request_json('GET', f"{self._prefix_path}/activity/site/shared/{site_key}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve shared site activity',
                             SiteActivityModel)

    def find_shared_site_records(self, site_key: str, start_time: datetime, end_time: datetime) -> SiteRecordsModel:
        start_millis = int(start_time.timestamp() * 1000)
        end_millis = int(end_time.timestamp() * 1000)
        return request_json('GET', f"{self._prefix_path}/activity/site/shared/records/{site_key}/{start_millis}/{end_millis}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve shared site records',
                             SiteRecordsModel)

    def preview_site_records(self, site_key: str, qc_config: QCConfigModel) -> dict:
        qc_data = stringify(qc_config)
        return request_json('POST', f"{self._prefix_path}/activity/site/records/{site_key}/preview",
                             self._session.build_headers(content=qc_data),
                             qc_data,
                             'Failed to preview site records')

    def preview_site_records_within_range(self, site_key: str, start_time: datetime, end_time: datetime, qc_config: QCConfigModel) -> dict:
        start_millis = int(start_time.timestamp() * 1000)
        end_millis = int(end_time.timestamp() * 1000)
        qc_data = stringify(qc_config)
        return request_json('POST', f"{self._prefix_path}/activity/site/records/{site_key}/preview/{start_millis}/{end_millis}",
                             self._session.build_headers(content=qc_data),
                             qc_data,
                             'Failed to preview site records within range')

    def find_site_model_field_groups(self, site_key: str) -> list[ModelFieldGroupModel]:
        return request_json('GET', f"{self._prefix_path}/activity/site/{site_key}/model-fields",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to find site model field groups',
                             ModelFieldGroupModel, many=True)

    def set_site_model_field_value(self, site_key: str, request: SetModelFieldValueRequestModel) -> list[ModelFieldGroupModel]:
        request_data = stringify(request)
        return request_json('PUT', f"{self._prefix_path}/activity/site/{site_key}/model-fields",
                             self._session.build_headers(content=request_data),
                             request_data,
                             'Failed to set site model field value',
                             ModelFieldGroupModel, many=True)

    def find_variable_screen(self, request: ActivityVariableScreenRequestModel) -> ActivityVariableScreenResultModel:
        data = stringify_model(request)
        return request_json('POST', f"{self._prefix_path}/activities/analytics/variable-screen",
                             self._session.build_headers(content=data), data,
                             'Failed to screen activities by variable statistic', ActivityVariableScreenResultModel)
