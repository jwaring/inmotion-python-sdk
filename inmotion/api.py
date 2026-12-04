from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any, Optional

from inmotion.hyperslab import Hyperslab
from inmotion.models import (
    DatasetDescriptionModel,
    DatasetDisplayModel,
    DatasetEdgesModel,
    DatasetListingModel,
    DatasetMappingAppliedModel,
    DatasetPropertiesModel,
    DatasetRangeModel,
    DatasetSampleRequestModel,
    DatasetSampleResultModel,
    DatasetMemberModel,
    DatasetProfileDataModel,
    DatasetProfileListModel,
    DatasetTransectListModel,
    DatasetTransectSectionModel,
    DatasetSetModel,
    ExplorerCatalogModel,
    ExplorerClusterModel,
    ExplorerTimeProfileModel,
    ExplorerBBoxModel,
    AccountAPIKeyCreatorModel,
    AccountAPIKeyModel,
    AccountAPIKeyResponseModel,
    AccountAPIKeyUpdatorModel,
    AccountDetailsModel,
    AccountDevKeyCreatorModel,
    AccountDevKeyModel,
    AccountDevKeyResponseModel,
    AccountDevKeyUpdatorModel,
    AccountMarkedForDeletionModel,
    AccountModel,
    AccountPrivilegesModel,
    AccountTagsModel,
    AccountUpdateBatchCommandModel,
    AccountUpdateBatchResultsModel,
    AccountUserSummaryModel,
    AddAccountMemberRequestModel,
    AccountUserUnregisteredModel,
    ActivitiesModel,
    ActivityConfigBadPeriodDetectRequestModel,
    ActivityConfigBadPeriodDetectResultModel,
    ActivityConfigBadPeriodMergeRequestModel,
    ActivityConfigBadPeriodMergeResultModel,
    ActivityConfigCustomDataUpdateModel,
    ActivityConfigDeleteResponseModel,
    ActivityConfigModel,
    ActivityConfigProcessingUpdateModel,
    ActivityConfigQCRegionGenerateRequestModel,
    ActivityConfigQCRegionGenerateResultModel,
    ActivityAnalyticsRequestModel,
    ActivityAnalyticsResultModel,
    ActivityBatchCommandsModel,
    ActivityBatchResultModel,
    ActivityConfigQCUpdateModel,
    ActivitySearchFilterModel,
    ActivityTrackMetricsResultModel,
    ActivityUpdateResponseModel,
    ActivityVariableStatsResultModel,
    CreateSiteActivityModel,
    CreateTrackActivityModel,
    DataChannelCreatorModel,
    DataStreamBlobSummaryModel,
    DataStreamCreatorModel,
    DataStreamDetailsModel,
    DataStreamFilterModel,
    DataStreamInvariantBlobMetadataModel,
    DataStreamRecordsBlobMetadataModel,
    DataStreamSummaryModel,
    DeviceConfigSyncRequestModel,
    DeviceConfigSyncResultModel,
    EventCreatorModel,
    ExternalAuditBatchModel,
    EventDetailsModel,
    EventLocationSummaryModel,
    EventNearbyFilterModel,
    EventUpdateModel,
    FolioDetailsModel,
    FolioItemModel,
    FolioLockModel,
    FolioModel,
    FolioRootModel,
    FolioSectionCreateModel,
    FolioSectionModel,
    FolioSectionUpdateModel,
    FolioSummaryModel,
    FolioValidationReportModel,
    LastActivitiesModel,
    MasterDataModel,
    MessageResponseModel,
    MfaBackupCodesModel,
    StatisticsModel,
    StatusMessageModel,
    MfaDisableRequestModel,
    MfaPreferredMethodRequestModel,
    MfaEnrollRequestModel,
    MfaStatusModel,
    FriendInviteInfoModel,
    FriendInviteModel,
    FriendInviteRequestModel,
    ModelFieldGroupModel,
    ModelSummaryModel,
    ModelTreeModel,
    MqttDeploymentRegistrationModel,
    MqttDeploymentUpdateModel,
    NearbyTrackModel,
    NearbyTracksFilterModel,
    OTCModel,
    QCConfigModel,
    SetModelFieldValueRequestModel,
    ShapeDetailsModel,
    ShapeGeneratorDetailsModel,
    RegionSearchFilterModel,
    RegionSearchResultModel,
    ShapeGeneratorModel,
    ShapeGeneratorSummaryModel,
    ShapeGeneratorUpdateModel,
    ShapeGeometryModel,
    ShapeModel,
    ShapeSummaryModel,
    ShapeUpdateModel,
    SiteActivityModel,
    SiteRecordsModel,
    StreamTagModel,
    StreamTagRequestModel,
    TotpBackupCodesRegenerateRequestModel,
    TotpConfirmRequestModel,
    TotpEnrollBeginRequestModel,
    TotpEnrollmentBeginResultModel,
    TrackActivityModel,
    TrackRecordsModel,
    UpdateSiteActivityModel,
    UpdateTrackActivityModel,
    UploadMetadataChangeCommandModel,
    UploadMetadataModel,
    UserAccountSummaryModel,
    UserAttributesModel,
    UserPasswordRequestModel,
    UserRegistrationModel,
    UserUnregisteredResponseModel,
    ActivityVariableScreenRequestModel,
    ActivityVariableScreenResultModel,
    AssetAtModel,
    AssetDataModel,
    AssetLoadModel,
    AssetModel,
    AssetRequestModel,
    AssetTagModel,
    AssetTagRequestModel,
    AssetTypeModel,
    DatasetCollectionModel,
    DatasetPlaceRequestModel,
    DatasetPlacedModel,
    EventEntryFilterModel,
    EventEntryModel,
    EventFormAnswersModel,
    EventFormModel,
    EventFormRevisionModel,
    EventFormSummaryModel,
    EventImageInspectionModel,
    EventImageModel,
    FormDetailsModel,
    FormSummaryModel,
    IngestValidationModel,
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

class InMotionActivities(ABC):
    @abstractmethod
    def find_activities(self, act_filter: ActivitySearchFilterModel) -> ActivitiesModel:
        """
        Retrieve all site based activities that contain observational data

        :param ActivitySearchFilterModel act_filter: The filter to apply to the search
        :return: The activities that match the filter
        :rtype: ActivitiesModel
        """
        pass

    @abstractmethod
    def search_tracks_by_region(self, region: RegionSearchFilterModel) -> RegionSearchResultModel:
        """
        Find the tracks of the session's account that may have been inside a latitude/longitude box, optionally during a
        period, with the stretches of time they were there. Candidates come from each track's overall extent and are refined
        against its roll-up position buckets; a track whose roll-ups are not built is reported over its whole extent with
        ``refined`` false. At most the 100 most recent candidates are refined, and ``truncated`` says when there were more.

        :param RegionSearchFilterModel region: The box, which must not cross the antimeridian, and the optional period
        :return: The tracks that meet the region
        :rtype: RegionSearchResultModel
        """
        pass

    @abstractmethod
    def find_activities_within_time_range(self, act_filter: ActivitySearchFilterModel, start: datetime, finish: datetime) -> ActivitiesModel:
        """
        Retrieve all site based activities that contain observational data within the specified time range.

        :param ActivitySearchFilterModel act_filter: The filter to apply to the search
        :param datetime start: The start of the time range (inclusive)
        :param datetime finish: The end of the time range (inclusive)
        :return: The activities that match the filter and time range
        :rtype: ActivitiesModel
        """
        pass

    @abstractmethod
    def find_latest_activity_stats(self, since: datetime, lite: bool = False) -> LastActivitiesModel:
        """ Retrieve the latest records for all activities since the provided date

        :param datetime since: The date/time to search from
        :param bool lite: If true, each sensor carries only its last value, without the statistics over the window
        :return: The latest activities since the specified date
        :rtype: LastActivitiesModel
        """
        pass

    @abstractmethod
    def find_latest_activity_stats_by_type(self, since: datetime, coord_conv: str, lite: bool = False) -> LastActivitiesModel:
        """ Retrieve the latest records for all activities of a specific Coordinate Convention since the provided date

        :param datetime since: The date/time to search from
        :param str coord_conv: The Coordinate Convention to restrict results to (see CoordinateConvention)
        :param bool lite: If true, each sensor carries only its last value, without the statistics over the window
        :return: The latest activities since the specified date
        :rtype: LastActivitiesModel
        """
        pass

    @abstractmethod
    def find_activity_master_data(self) -> MasterDataModel:
        """ Fetch master data related to activities (profile types and activity types)

        :return: The activity master data
        :rtype: MasterDataModel
        """
        pass

    @abstractmethod
    def find_activity_analytics(self, request: ActivityAnalyticsRequestModel) -> ActivityAnalyticsResultModel:
        """ Retrieve grouped activity counts across one or more accounts (or, if none are
        supplied, every account the caller can access)

        :param ActivityAnalyticsRequestModel request: The accounts, filter, and grouping to apply
        :return: The grouped activity counts
        :rtype: ActivityAnalyticsResultModel
        """
        pass

    @abstractmethod
    def find_activity_track_metrics(self, request: ActivityAnalyticsRequestModel) -> ActivityTrackMetricsResultModel:
        """ Retrieve aggregate track metrics (distance/ascent/descent/duration/speed) across one
        or more accounts, for TRACK-kind activities only

        :param ActivityAnalyticsRequestModel request: The accounts, filter, and grouping to apply
        :return: The grouped track metrics
        :rtype: ActivityTrackMetricsResultModel
        """
        pass

    @abstractmethod
    def find_activity_variable_stats(self, request: ActivityAnalyticsRequestModel) -> ActivityVariableStatsResultModel:
        """ Retrieve aggregate, per-standard-data-type variable statistics across one or more
        accounts, for TRACK-kind activities only

        :param ActivityAnalyticsRequestModel request: The accounts, filter, and grouping to apply
        :return: The grouped variable statistics
        :rtype: ActivityVariableStatsResultModel
        """
        pass

    @abstractmethod
    def batch_record_update(self, commands: ActivityBatchCommandsModel) -> list[ActivityBatchResultModel]:
        """ Apply a batch of track and/or site activity create/update commands in a single request

        :param ActivityBatchCommandsModel commands: The batch of track and/or site commands to apply
        :return: The per-command results, matched back to their command via `seqKey`
        :rtype: list[ActivityBatchResultModel]
        """
        pass

    @abstractmethod
    def create_track_activity(self, activity: CreateTrackActivityModel) -> ActivityUpdateResponseModel:
        """ Create a track activity based on the definition

        :param CreateTrackActivityModel activity: The definition of the track activity to create
        :return: The response from the creation of the activity
        :rtype: ActivityUpdateResponseModel
        """
        pass

    @abstractmethod
    def update_track_activity(self, track_key: str, activity: UpdateTrackActivityModel) -> ActivityUpdateResponseModel:
        """ Update a track activity based on the definition

        :param str track_key: The unique key of the track activity to update
        :param UpdateTrackActivityModel activity: The updated definition of the track activity
        :return: The response from the update of the activity
        """
        pass

    @abstractmethod
    def find_track_activity(self, track_key: str) -> TrackActivityModel:
        """ Retrieve the details for the requested inMotion track

        :param str track_key: The unique key of the track activity to retrieve
        :return: The details of the track activity
        :rtype: TrackActivityDetails
        """
        pass

    @abstractmethod
    def delete_track_activity(self, track_key: str) -> None:
        """ Delete a track activity and all of its associated records

        :param str track_key: The unique key of the track activity to delete
        """
        pass

    @abstractmethod
    def finish_track_activity(self, track_key: str) -> None:
        """ Make a track that was created with ``uploadState="uploading"`` visible, once all its records are sent

        :param str track_key: The unique key of the track activity to finish
        """
        pass

    @abstractmethod
    def unlock_track_activity(self, track_key: str) -> None:
        """ Unlock a track activity so that it can be modified or updated

        :param str track_key: The unique key of the track activity to unlock
        """
        pass

    @abstractmethod
    def get_track_records(self, track_key: str, start_time: Optional[datetime], end_time: Optional[datetime],
                          units: Optional[str] = None) -> TrackRecordsModel:
        """ Retrieve records from inMotion within the requested time-period

        :param str track_key: The unique key of the track activity to retrieve records from
        :param Optional[datetime] start_time: The start of the time range (inclusive)
        :param Optional[datetime] end_time: The end of the time range (inclusive)
        :param Optional[str] units: Pass 'base' to receive the values in the units they are stored in, not the display
            units of the user's unit system. The units are named in the response metadata.
        :return: The records for the track activity within the specified time range
        :rtype: TrackRecords
        """
        pass

    @abstractmethod
    def find_all_track_records(self, track_key: str, after: Optional[datetime] = None,
                               units: Optional[str] = None) -> TrackRecordsModel:
        """ Retrieve the records for a track activity, without an upper time restriction

        :param str track_key: The unique key of the track activity to retrieve records from
        :param Optional[datetime] after: If given, only records recorded after this time are returned. The
            statistics and markers are still those of the whole track, and `lastRecorded` on the result
            gives the time of the track's final record - pass it back as `after` to poll for new records.
        :param Optional[str] units: Pass 'base' to receive the values in the units they are stored in, not the display
            units of the user's unit system. The units are named in the response metadata.
        :return: The records for the track activity
        :rtype: TrackRecordsModel
        """
        pass

    @abstractmethod
    def publish_track_records(self, track_key: str, records: dict[str, list[int | float]]) -> ActivityUpdateResponseModel:
        """ Publish a set of track records to inmotion

        :param str track_key: The unique key of the track activity to publish records to
        :param dict[str, list[int | float]] records: The records to publish, where the key is the field name and the value is a list of values
        :return: The response from the publish of the records
        :rtype: ActivityUpdateResponseModel
        """
        pass

    @abstractmethod
    def download_track_records(self, track_key: str, file_format: str) -> bytes:
        """ Download the records of a track activity in the requested format

        :param str track_key: The unique key of the track activity to download records from
        :param str file_format: The format to download the records in ('csv', 'json' or 'gpx')
        :return: The raw file content
        :rtype: bytes
        """
        pass

    @abstractmethod
    def share_track_activity(self, track_key: str, kind: str) -> None:
        """ Share a track activity

        :param str track_key: The unique key of the track activity to share
        :param str kind: The kind of sharing to apply ('any' or 'private')
        """
        pass

    @abstractmethod
    def unshare_track_activity(self, track_key: str, kind: str) -> None:
        """ Remove sharing from a track activity

        :param str track_key: The unique key of the track activity to unshare
        :param str kind: The kind of sharing to revoke
        """
        pass

    @abstractmethod
    def find_shared_track_activity(self, track_key: str) -> TrackActivityModel:
        """ Retrieve the details of a shared track activity

        :param str track_key: The unique key of the shared track activity to retrieve
        :return: The details of the shared track activity
        :rtype: TrackActivityModel
        """
        pass

    @abstractmethod
    def find_all_shared_track_records(self, track_key: str) -> TrackRecordsModel:
        """ Retrieve all records of a shared track activity

        :param str track_key: The unique key of the shared track activity to retrieve records from
        :return: All records for the shared track activity
        :rtype: TrackRecordsModel
        """
        pass

    @abstractmethod
    def convert_track_to_route(self, track_key: str, name: Optional[str] = None) -> str:
        """ Create a new, standalone Coverage/Route Shape from a track activity's GPS records.
        The original track is left untouched - this is a derived record, not an in-place nature
        change. Gated by the "track-to-shape" account feature.

        :param str track_key: The unique key of the track activity to convert
        :param Optional[str] name: An optional name for the new Route shape. Defaults to
            "<track name> (Route)" when omitted.
        :return: The new shape's key
        :rtype: str
        """
        pass

    @abstractmethod
    def preview_track_records(self, track_key: str, qc_config: QCConfigModel) -> dict:
        """ Retrieve records for a track activity with an ephemeral QC configuration applied. The
        config is not saved.

        :param str track_key: The unique key of the track activity to preview records for
        :param QCConfigModel qc_config: The ephemeral QC configuration to apply
        :return: The previewed records, as a raw dict (no fixed schema is declared server-side)
        :rtype: dict
        """
        pass

    @abstractmethod
    def preview_track_records_within_range(self, track_key: str, start_time: datetime, end_time: datetime, qc_config: QCConfigModel) -> dict:
        """ Retrieve records for a track activity within a time range with an ephemeral QC
        configuration applied. The config is not saved.

        :param str track_key: The unique key of the track activity to preview records for
        :param datetime start_time: The start of the time range (inclusive)
        :param datetime end_time: The end of the time range (inclusive)
        :param QCConfigModel qc_config: The ephemeral QC configuration to apply
        :return: The previewed records, as a raw dict (no fixed schema is declared server-side)
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_track_model_field_groups(self, track_key: str) -> list[ModelFieldGroupModel]:
        """ Find a track activity's custom classification field values - one field group per
        active classification tag on this track.

        :param str track_key: The unique key of the track activity
        :return: The track activity's active classification field groups
        :rtype: list[ModelFieldGroupModel]
        """
        pass

    @abstractmethod
    def set_track_model_field_value(self, track_key: str, request: SetModelFieldValueRequestModel) -> list[ModelFieldGroupModel]:
        """ Set (or, if value is omitted/blank on an optional field, clear) one custom
        classification field's value for one active tag on a track activity.

        :param str track_key: The unique key of the track activity
        :param SetModelFieldValueRequestModel request: The field value to set
        :return: The track activity's active classification field groups, including the updated value
        :rtype: list[ModelFieldGroupModel]
        """
        pass

    @abstractmethod
    def create_site_activity(self, activity: CreateSiteActivityModel) -> ActivityUpdateResponseModel:
        """ Create a site activity based on the definition

        :param CreateSiteActivityModel activity: The definition of the site activity to create
        :return: The response from the creation of the activity
        :rtype: ActivityUpdateResponseModel
        """
        pass

    @abstractmethod
    def update_site_activity(self, site_key: str, activity: UpdateSiteActivityModel) -> ActivityUpdateResponseModel:
        """ Update a site activity based on the definition

        :param str site_key: The unique key of the site activity to update
        :param UpdateSiteActivityModel activity: The updated definition of the site activity
        :return: The response from the update of the activity
        :rtype: ActivityUpdateResponseModel
        """
        pass

    @abstractmethod
    def find_site_activity(self, site_key: str) -> SiteActivityModel:
        """ Retrieve the details for the requested inMotion site

        :param str site_key: The unique key of the site activity to retrieve
        :return: The details of the site activity
        :rtype: SiteActivityModel

        """
        pass

    @abstractmethod
    def delete_site_activity(self, site_key: str) -> None:
        """ Delete a site activity and all of its associated records

        :param str site_key: The unique key of the site activity to delete
        """
        pass

    @abstractmethod
    def unlock_site_activity(self, site_key: str) -> None:
        """ Unlock a site activity so that it can be modified or updated

        :param str site_key: The unique key of the site activity to unlock
        """
        pass

    @abstractmethod
    def get_site_records(self, site_key: str, start_time: Optional[datetime], end_time: Optional[datetime],
                         units: Optional[str] = None) -> SiteRecordsModel:
        """ Retrieve records from inMotion within the requested time-period

        :param str site_key: The unique key of the site activity to retrieve records from
        :param Optional[datetime] start_time: The start of the time range (inclusive)
        :param Optional[datetime] end_time: The end of the time range (inclusive)
        :param Optional[str] units: Pass 'base' to receive the values in the units they are stored in, not the display
            units of the user's unit system. The units are named in the response metadata.
        :return: The records for the site activity within the specified time range
        :rtype: SiteRecords
        """
        pass

    @abstractmethod
    def find_all_site_records(self, site_key: str, after: Optional[datetime] = None,
                              units: Optional[str] = None) -> SiteRecordsModel:
        """ Retrieve all records for a site activity, without a time range restriction

        :param str site_key: The unique key of the site activity to retrieve records from
        :param Optional[datetime] after: If given, only records recorded after this time are returned. The
            statistics are still those of all the records, and `lastRecorded` on the result gives the time
            of the final record - pass it back as `after` to poll for new records.
        :param Optional[str] units: Pass 'base' to receive the values in the units they are stored in, not the display
            units of the user's unit system. The units are named in the response metadata.
        :return: All records for the site activity
        :rtype: SiteRecordsModel
        """
        pass

    @abstractmethod
    def publish_site_records(self, site_key: str, records: dict[str, list[int | float]]) -> ActivityUpdateResponseModel:
        """ Publish a set of site records to inmotion

        :param str site_key: The unique key of the site activity to publish records to
        :param dict[str, list[int | float]] records: The records to publish, where
        :return: The response from the publish of the records
        :rtype: ActivityUpdateResponseModel
        """
        pass

    @abstractmethod
    def download_site_records(self, site_key: str, file_format: str) -> bytes:
        """ Download the records of a site activity in the requested format

        :param str site_key: The unique key of the site activity to download records from
        :param str file_format: The format to download the records in ('csv', 'json' or 'gpx')
        :return: The raw file content
        :rtype: bytes
        """
        pass

    @abstractmethod
    def share_site_activity(self, site_key: str, kind: str) -> None:
        """ Share a site activity

        :param str site_key: The unique key of the site activity to share
        :param str kind: The kind of sharing to apply ('any' or 'private')
        """
        pass

    @abstractmethod
    def unshare_site_activity(self, site_key: str, kind: str) -> None:
        """ Remove sharing from a site activity

        :param str site_key: The unique key of the site activity to unshare
        :param str kind: The kind of sharing to revoke
        """
        pass

    @abstractmethod
    def find_shared_site_activity(self, site_key: str) -> SiteActivityModel:
        """ Retrieve the details of a shared site activity

        :param str site_key: The unique key of the shared site activity to retrieve
        :return: The details of the shared site activity
        :rtype: SiteActivityModel
        """
        pass

    @abstractmethod
    def find_shared_site_records(self, site_key: str, start_time: datetime, end_time: datetime) -> SiteRecordsModel:
        """ Retrieve records of a shared site activity within the requested time-period

        :param str site_key: The unique key of the shared site activity to retrieve records from
        :param datetime start_time: The start of the time range (inclusive)
        :param datetime end_time: The end of the time range (inclusive)
        :return: The records for the shared site activity within the specified time range
        :rtype: SiteRecordsModel
        """
        pass

    @abstractmethod
    def preview_site_records(self, site_key: str, qc_config: QCConfigModel) -> dict:
        """ Retrieve records for a site activity with an ephemeral QC configuration applied. The
        config is not saved.

        :param str site_key: The unique key of the site activity to preview records for
        :param QCConfigModel qc_config: The ephemeral QC configuration to apply
        :return: The previewed records, as a raw dict (no fixed schema is declared server-side)
        :rtype: dict
        """
        pass

    @abstractmethod
    def preview_site_records_within_range(self, site_key: str, start_time: datetime, end_time: datetime, qc_config: QCConfigModel) -> dict:
        """ Retrieve records for a site activity within a time range with an ephemeral QC
        configuration applied. The config is not saved.

        :param str site_key: The unique key of the site activity to preview records for
        :param datetime start_time: The start of the time range (inclusive)
        :param datetime end_time: The end of the time range (inclusive)
        :param QCConfigModel qc_config: The ephemeral QC configuration to apply
        :return: The previewed records, as a raw dict (no fixed schema is declared server-side)
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_site_model_field_groups(self, site_key: str) -> list[ModelFieldGroupModel]:
        """ Find a site activity's custom classification field values - one field group per
        active classification tag on this site.

        :param str site_key: The unique key of the site activity
        :return: The site activity's active classification field groups
        :rtype: list[ModelFieldGroupModel]
        """
        pass

    @abstractmethod
    def set_site_model_field_value(self, site_key: str, request: SetModelFieldValueRequestModel) -> list[ModelFieldGroupModel]:
        """ Set (or, if value is omitted/blank on an optional field, clear) one custom
        classification field's value for one active tag on a site activity.

        :param str site_key: The unique key of the site activity
        :param SetModelFieldValueRequestModel request: The field value to set
        :return: The site activity's active classification field groups, including the updated value
        :rtype: list[ModelFieldGroupModel]
        """
        pass

    @abstractmethod
    def find_variable_screen(self, request: ActivityVariableScreenRequestModel) -> ActivityVariableScreenResultModel:
        """ Screen activities by one of their own variable statistics.

        :param ActivityVariableScreenRequestModel request: The accounts, variable, statistic and bounds
        :return: The activities that pass
        """
        pass


class InMotionEvents(ABC):
    """ Event management: an Activity peer of Track/Site whose payload is arbitrary (photo,
    sqlite file, diagnostics, ...) rather than structured hyperslab data. An event is a single
    point in space/time, optionally carrying a thumbnail/icon. """

    @abstractmethod
    def create_event(self, event: EventCreatorModel) -> EventDetailsModel:
        """ Create an event associated with a specific account

        :param EventCreatorModel event: The definition of the event to create. A captured
            location is required; a thumbnail/icon is optional.
        :return: The created event's details
        :rtype: EventDetailsModel
        """
        pass

    @abstractmethod
    def update_event(self, key: str, event: EventUpdateModel) -> EventDetailsModel:
        """ Update an existing event's underlying data stream metadata, and optionally its
        captured location and/or thumbnail. Omitting `location` or `thumbnail` leaves the
        existing value unchanged - there is no way to clear either back to unset once set.

        :param str key: The unique key of the event to update
        :param EventUpdateModel event: The updated definition of the event
        :return: The updated event's details
        :rtype: EventDetailsModel
        """
        pass

    @abstractmethod
    def find_event(self, key: str) -> EventDetailsModel:
        """ Find an event by its unique key

        :param str key: The unique key of the event
        :return: The event's details
        :rtype: EventDetailsModel
        """
        pass

    @abstractmethod
    def delete_event(self, key: str) -> None:
        """ Delete an event by its unique key, along with all of its associated data

        :param str key: The unique key of the event to delete
        """
        pass

    @abstractmethod
    def unlock_event(self, key: str) -> None:
        """ Unlock an event so that it can be modified or updated again after having been locked

        :param str key: The unique key of the event to unlock
        """
        pass

    @abstractmethod
    def find_events(self, data_stream_filter: DataStreamFilterModel) -> list[DataStreamSummaryModel]:
        """ Find event summaries matching a data stream filter (account, name, source, etc.),
        constrained server-side to events regardless of what's supplied

        :param DataStreamFilterModel data_stream_filter: The filter to apply to the search
        :return: Summaries of the matching events
        :rtype: list[DataStreamSummaryModel]
        """
        pass

    @abstractmethod
    def find_nearby_events(self, nearby_filter: EventNearbyFilterModel) -> list[EventLocationSummaryModel]:
        """ Find events within a spatio-temporal bounding box, constrained to a supplied set of
        accounts (never unconstrained - an empty `accounts` list returns no results)

        :param EventNearbyFilterModel nearby_filter: The accounts and spatio-temporal bounds to search
        :return: The events found within the requested window
        :rtype: list[EventLocationSummaryModel]
        """
        pass

    @abstractmethod
    def find_event_entries(self, request: EventEntryFilterModel) -> list[EventEntryModel]:
        """ List Events by account, owner, time, text, category or area, newest first.

        :param EventEntryFilterModel request: Which events to list
        :return: The events
        """
        pass

    @abstractmethod
    def find_event_form(self, key: str) -> EventFormModel:
        """ The answers an Event carries to a form.

        :param str key: The event
        :return: The form answers
        """
        pass

    @abstractmethod
    def find_event_form_revisions(self, key: str) -> list[EventFormRevisionModel]:
        """ The history of an Event's form.

        :param str key: The event
        :return: The revisions
        """
        pass

    @abstractmethod
    def save_event_form(self, key: str, answers: EventFormAnswersModel) -> EventFormModel:
        """ Save the answers of a draft. The first save names the form; an empty answer clears a question.

        :param str key: The event
        :param EventFormAnswersModel answers: The form and the answers
        :return: The form answers
        """
        pass

    @abstractmethod
    def submit_event_form(self, key: str) -> EventFormModel:
        """ Submit an Event's form. A submitted form can no longer change its photo or table.

        :param str key: The event
        :return: The form answers
        """
        pass

    @abstractmethod
    def reopen_event_form(self, key: str) -> EventFormModel:
        """ Reopen a submitted form as a draft.

        :param str key: The event
        :return: The form answers
        """
        pass

    @abstractmethod
    def discard_event_form(self, key: str) -> None:
        """ Discard a form draft.

        :param str key: The event
        """
        pass

    @abstractmethod
    def pin_event(self, host_key: str, key: str) -> None:
        """ Attach an Event to a track, site, shape or data product, so it is shown with it. Needs contributor access to the host.

        :param str host_key: The track, site, shape or data product
        :param str key: The event
        """
        pass

    @abstractmethod
    def unpin_event(self, host_key: str, key: str) -> None:
        """ Take an Event off what it is pinned to. The Event is kept.

        :param str host_key: The host
        :param str key: The event
        """
        pass

    @abstractmethod
    def inspect_event_image(self, image: bytes, content_type: str = 'image/jpeg') -> EventImageInspectionModel:
        """ Check that a JPEG or PNG is accepted and learn what it holds (place and time taken), without storing it.

        :param bytes image: The image
        :param str content_type: `image/jpeg` or `image/png`
        :return: What the photo says
        """
        pass

    @abstractmethod
    def set_event_image(self, key: str, image: bytes, content_type: str = 'image/jpeg') -> EventImageModel:
        """ Store a JPEG or PNG as the Event's photo, replacing any earlier one. Three renditions are made (small, medium, large).

        :param str key: The event
        :param bytes image: The image
        :param str content_type: `image/jpeg` or `image/png`
        :return: The stored photo
        """
        pass

    @abstractmethod
    def find_event_image(self, key: str) -> EventImageModel:
        """ The photo an Event carries, with the size and type of the original and each rendition.

        :param str key: The event
        :return: The photo
        """
        pass

    @abstractmethod
    def find_event_image_rendition(self, key: str, rendition: str) -> bytes:
        """ The bytes of the original or of a rendition.

        :param str key: The event
        :param str rendition: `original`, `small`, `medium` or `large`
        :return: The image bytes
        """
        pass

    @abstractmethod
    def delete_event_image(self, key: str) -> None:
        """ Remove an Event's photo and renditions.

        :param str key: The event
        """
        pass

    @abstractmethod
    def set_event_table(self, key: str, csv: str | bytes) -> dict:
        """ Store a CSV with a heading row as the Event's table, replacing any earlier one.

        :param str|bytes csv: The CSV
        :return: What the table holds
        """
        pass

    @abstractmethod
    def set_event_table_layout(self, key: str, layout: dict) -> dict:
        """ Store how the table is to be read, kept as given.

        :param str key: The event
        :param dict layout: The layout
        :return: The stored layout
        """
        pass

    @abstractmethod
    def find_event_table(self, key: str) -> dict:
        """ What an Event's table holds: its columns, rows and size.

        :param str key: The event
        :return: The table summary
        """
        pass

    @abstractmethod
    def open_event_table(self, key: str) -> bytes:
        """ The Event's table as uploaded.

        :param str key: The event
        :return: The CSV bytes
        """
        pass

    @abstractmethod
    def delete_event_table(self, key: str) -> None:
        """ Remove an Event's table and its data.

        :param str key: The event
        """
        pass


class InMotionAccounts(ABC):
    @abstractmethod
    def find_account(self, account_key: str) -> AccountDetailsModel:
        """ Find an account by its unique key

        :param str account_key: The unique key of the account
        :return: The account details
        :rtype: AccountDetailsModel
        """
        pass

    @abstractmethod
    def find_account_tags(self, account_key: str) -> AccountTagsModel:
        """ Find the tags associated with an account

        :param str account_key: The unique key of the account
        :return: The account's tags
        :rtype: AccountTagsModel
        """
        pass

    @abstractmethod
    def update_account(self, account_key: str, account: AccountModel) -> AccountDetailsModel:
        """ Update the details of an existing account

        :param str account_key: The unique key of the account to update
        :param AccountModel account: The updated account definition
        :return: The updated account details
        :rtype: AccountDetailsModel
        """
        pass

    @abstractmethod
    def find_account_users(self, account_key: str) -> list[AccountUserSummaryModel]:
        """ Retrieve the users associated with an account

        :param str account_key: The unique key of the account
        :return: The users linked to the account
        :rtype: list[AccountUserSummaryModel]
        """
        pass

    @abstractmethod
    def register_account_user(self, account_key: str, user_key: str, privileges: AccountPrivilegesModel) -> list[AccountUserSummaryModel]:
        """ Register a user to an account

        :param str account_key: The unique key of the account
        :param str user_key: The unique key of the user to register
        :param AccountPrivilegesModel privileges: The privileges to grant the user on the account
        :return: The users linked to the account after registration
        :rtype: list[AccountUserSummaryModel]
        """
        pass

    @abstractmethod
    def unregister_account_user(self, account_key: str, user_key: str) -> AccountUserUnregisteredModel:
        """ Unregister a user from an account

        :param str account_key: The unique key of the account
        :param str user_key: The unique key of the user to unregister
        :return: The result of the unregister operation
        :rtype: AccountUserUnregisteredModel
        """
        pass

    @abstractmethod
    def batch_update_account_users(self, account_key: str, commands: list[AccountUpdateBatchCommandModel]) -> AccountUpdateBatchResultsModel:
        """ Apply a batch of register, unregister, or update actions to the users of an account

        :param str account_key: The unique key of the account
        :param list[AccountUpdateBatchCommandModel] commands: The batch of commands to apply
        :return: The results of the batch update
        :rtype: AccountUpdateBatchResultsModel
        """
        pass

    @abstractmethod
    def create_account_only(self, account: AccountModel) -> AccountDetailsModel:
        """ Create a new free personal account that is not yet associated with any user

        :param AccountModel account: The definition of the account to create
        :return: The created account's details
        :rtype: AccountDetailsModel
        """
        pass

    @abstractmethod
    def request_account_data(self, account_key: str) -> StatusMessageModel:
        """ Request a copy of all the account's data, which is prepared and sent to the owner.
        Limited to a few requests per day.

        :param str account_key: The unique key of the account (the caller must own it)
        :return: The status of the request
        :rtype: StatusMessageModel
        """
        pass

    @abstractmethod
    def mark_account_for_deletion(self, account_key: str, and_user: bool) -> AccountMarkedForDeletionModel:
        """ Mark an account for deletion

        :param str account_key: The unique key of the account to mark for deletion
        :param bool and_user: Whether the associated user should also be marked for deletion
        :return: The result of the mark-for-deletion operation
        :rtype: AccountMarkedForDeletionModel
        """
        pass

    @abstractmethod
    def find_my_accounts(self) -> list[UserAccountSummaryModel]:
        """ Fetch the accounts associated with the authenticated user

        :return: The caller's summary of each account
        :rtype: list[UserAccountSummaryModel]
        """
        pass

    @abstractmethod
    def fetch_global_device_configs(self) -> dict:
        """ Fetch the system-wide default Device Configs (global tier), for runtime consumers to
        merge with an account's own tier themselves - never merged here. Not account-scoped.

        :return: A raw dict shaped `{ deviceConfigs: [{name, version, yaml}] }`
        :rtype: dict
        """
        pass

    @abstractmethod
    def sync_device_configs(self, request: DeviceConfigSyncRequestModel) -> DeviceConfigSyncResultModel:
        """ Fetch only the Device Config changes (global tier and a set of accounts) since a
        given time, in one call

        :param DeviceConfigSyncRequestModel request: The sync window and accounts to include
        :return: The delta - entries changed since `since`, plus tombstones
        :rtype: DeviceConfigSyncResultModel
        """
        pass

    @abstractmethod
    def add_account_member(self, account_key: str, request: AddAccountMemberRequestModel) -> dict:
        """ Add someone to an account by username or email. If the value resolves to an existing inMotion
        user they are registered immediately; otherwise (given `consent`) an external invite is sent instead.
        Requires account admin.

        :param str account_key: The unique key of the account
        :param AddAccountMemberRequestModel request: Who to add, the access to grant, and the consent/message
            used only if an invite has to be sent
        :return: A dict discriminated by `kind` - `"member"` (with `user`, an account user summary) or
            `"invite"` (with `invite`, a friend-invite)
        :rtype: dict
        """
        pass

    @abstractmethod
    def send_friend_invite(self, account_key: str, request: FriendInviteRequestModel) -> FriendInviteModel:
        """ Invite someone who is not yet an inMotion user to join an account, by email. Rejected if the
        email already belongs to a registered user. Requires account admin; rate limited per address.

        :param str account_key: The unique key of the account
        :param FriendInviteRequestModel request: The email to invite, `consent` (must be true) and an
            optional personal note (max 200 characters)
        :return: The created invite
        :rtype: FriendInviteModel
        """
        pass

    @abstractmethod
    def list_friend_invites(self, account_key: str) -> list[FriendInviteModel]:
        """ List the friend-invites sent from an account. Requires account admin.

        :param str account_key: The unique key of the account
        :return: The account's invites, whatever their status
        :rtype: list[FriendInviteModel]
        """
        pass

    @abstractmethod
    def revoke_friend_invite(self, account_key: str, token: str) -> FriendInviteModel:
        """ Cancel a still-pending friend-invite so it can no longer be accepted. No-op if it was already
        accepted or revoked. Requires account admin.

        :param str account_key: The unique key of the account
        :param str token: The invite's token
        :return: The invite, as it now stands
        :rtype: FriendInviteModel
        """
        pass

    @abstractmethod
    def list_activity_types(self, account_key: str) -> list[dict]:
        """ List every Activity Type (global and account-scoped custom, each tagged its own `source`)
        browsable by an account.

        :param str account_key: The unique key of the account
        :return: Every Activity Type entry, as raw dicts (no fixed schema is declared server-side)
        :rtype: list[dict]
        """
        pass

    @abstractmethod
    def find_account_activity_master_data(self, account_key: str) -> dict:
        """ Fetch master data (profile types, standard data types and activity types) for an account.
        Same shape as `InMotionActivities.find_activity_master_data`, but the activity types are the
        account's merged set - the global catalog plus its own custom Activity Types, the account's
        winning on a key collision. Readable by any account member.

        :param str account_key: The unique key of the account
        :return: The account's merged master data, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def create_activity_type(self, account_key: str, yaml_document: str) -> dict:
        """ Create an account-scoped custom Activity Type. Requires the "custom-activity-type" account
        feature. Fails if the account already has a custom Activity Type at that key.

        :param str account_key: The unique key of the account
        :param str yaml_document: A standalone single-entry YAML document; its identity is its own `key` field
        :return: The created Activity Type entry, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_activity_type(self, account_key: str, key: str, yaml_document: str) -> dict:
        """ Update an account-scoped custom Activity Type. Requires the "custom-activity-type" account
        feature. Fails if none exists yet at `key` (use create_activity_type), or if the document's own
        `key` field doesn't match `key`.

        :param str account_key: The unique key of the account
        :param str key: The key of the custom Activity Type to update
        :param str yaml_document: A standalone single-entry YAML document
        :return: The updated Activity Type entry, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_activity_type(self, account_key: str, key: str) -> None:
        """ Delete an account-scoped custom Activity Type. Idempotent. Requires the "custom-activity-type"
        account feature.

        :param str account_key: The unique key of the account
        :param str key: The key of the custom Activity Type to delete
        """
        pass

    @abstractmethod
    def list_standard_data_types(self, account_key: str) -> list[dict]:
        """ List every Standard Data Type entry (global and account, each tagged its own
        `source`) visible to an account. Requires the "custom-sdt" account feature.

        :param str account_key: The unique key of the account
        :return: Every Standard Data Type entry, as raw dicts (no fixed schema is declared server-side)
        :rtype: list[dict]
        """
        pass

    @abstractmethod
    def create_standard_data_type(self, account_key: str, yaml_document: str) -> dict:
        """ Create an account-scoped Standard Data Type override. Requires the "custom-sdt"
        account feature. Fails if the account already has an override at the document's own
        `key`, or the document references an unknown `variant-type`.

        :param str account_key: The unique key of the account
        :param str yaml_document: A standalone single-entry YAML document; its identity is its own `key` field
        :return: The created Standard Data Type entry, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_standard_data_type(self, account_key: str, key: str, yaml_document: str) -> dict:
        """ Update an account-scoped Standard Data Type override. Fails if no override exists yet
        at `key` (use create instead), or if the document's own `key` field doesn't match.
        Requires the "custom-sdt" account feature.

        :param str account_key: The unique key of the account
        :param str key: The key of the Standard Data Type override to update
        :param str yaml_document: The replacement standalone single-entry YAML document
        :return: The updated Standard Data Type entry, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_standard_data_type(self, account_key: str, key: str) -> None:
        """ Delete an account-scoped Standard Data Type override. Idempotent. Requires the
        "custom-sdt" account feature.

        :param str account_key: The unique key of the account
        :param str key: The key of the Standard Data Type override to delete
        """
        pass

    @abstractmethod
    def list_standard_data_variant_types(self, account_key: str) -> list[dict]:
        """ List every Standard Data Variant Type entry (global and account, each tagged its own
        `source`) visible to an account. Requires the "custom-sdt" account feature.

        :param str account_key: The unique key of the account
        :return: Every Standard Data Variant Type entry, as raw dicts
        :rtype: list[dict]
        """
        pass

    @abstractmethod
    def create_standard_data_variant_type(self, account_key: str, yaml_document: str) -> dict:
        """ Create an account-scoped Standard Data Variant Type override. Requires the
        "custom-sdt" account feature. Fails if the account already has an override at the
        document's own `key`.

        :param str account_key: The unique key of the account
        :param str yaml_document: A standalone single-entry YAML document; its identity is its own `key` field
        :return: The created Standard Data Variant Type entry, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_standard_data_variant_type(self, account_key: str, key: str, yaml_document: str) -> dict:
        """ Update an account-scoped Standard Data Variant Type override. Fails if no override
        exists yet at `key`, or if the document's own `key` field doesn't match. Requires the
        "custom-sdt" account feature.

        :param str account_key: The unique key of the account
        :param str key: The key of the Standard Data Variant Type override to update
        :param str yaml_document: The replacement standalone single-entry YAML document
        :return: The updated Standard Data Variant Type entry, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_standard_data_variant_type(self, account_key: str, key: str) -> None:
        """ Delete an account-scoped Standard Data Variant Type override. Fails, naming the
        referencing Data Type keys, if any of the account's own Data Types currently reference
        this variant type. Idempotent otherwise. Requires the "custom-sdt" account feature.

        :param str account_key: The unique key of the account
        :param str key: The key of the Standard Data Variant Type override to delete
        """
        pass

    @abstractmethod
    def fetch_device_configs(self, account_key: str, preview: bool = False) -> dict:
        """ Fetch an account's own tier of Device Configs, for runtime consumers to merge with
        the global tier themselves - never merged here. Always succeeds with an empty list if
        nothing has been published yet.

        :param str account_key: The unique key of the account
        :param bool preview: If True, serves the in-progress development version per name where
            one exists (falling back to published) - restricted to the account's admins/owners
        :return: A raw dict shaped `{ deviceConfigs: [{name, version, yaml}] }`
        :rtype: dict
        """
        pass

    @abstractmethod
    def list_device_configs(self, account_key: str) -> dict:
        """ List every version of every one of the account's named Device Configs, for an
        editing UI. Requires the "custom-device-config" account feature.

        :param str account_key: The unique key of the account
        :return: A raw dict shaped `{ deviceConfigs: [...] }`
        :rtype: dict
        """
        pass

    @abstractmethod
    def create_device_config(self, account_key: str, yaml_document: str) -> dict:
        """ Validate and create a brand-new Device Config at version 1, status development.
        Requires the "custom-device-config" account feature. Fails if a Device Config with that
        name already exists for this account.

        :param str account_key: The unique key of the account
        :param str yaml_document: The Device Config document; its identity is its own `profile.name` field
        :return: The new Device Config's id/version/status/yaml/updatedAt/updatedBy, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def save_device_config(self, account_key: str, name: str, yaml_document: str) -> dict:
        """ Validate and save new content to the current development version of a named Device
        Config, in place. Requires the "custom-device-config" account feature. Fails if no
        development version is in progress.

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config
        :param str yaml_document: The replacement Device Config document
        :return: The updated Device Config version, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_device_config(self, account_key: str, name: str) -> None:
        """ Delete every version of a named Device Config. Requires the "custom-device-config"
        account feature. Idempotent.

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config to delete
        """
        pass

    @abstractmethod
    def start_device_config_development(self, account_key: str, name: str) -> dict:
        """ Branch a new development version off the current published one for an existing name.
        Requires the "custom-device-config" account feature. Fails if the name does not exist yet
        (use create), a development version is already in progress, or there is no published
        version to branch from.

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config
        :return: The new development version, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def discard_device_config_development(self, account_key: str, name: str) -> None:
        """ Delete the current development version outright, without publishing it. Requires the
        "custom-device-config" account feature. Idempotent - succeeds even if none is in progress.

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config
        """
        pass

    @abstractmethod
    def publish_device_config(self, account_key: str, name: str, semantic_version: str) -> dict:
        """ Flip the current development version's status to published in place. Requires the
        "custom-device-config" account feature. Fails if no development version is in progress,
        or if `semantic_version` is not strictly greater than this name's current published
        semantic version (if any).

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config
        :param str semantic_version: The human-authored major.minor.patch version for this publish
        :return: The now-published version, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def withdraw_device_config(self, account_key: str, name: str, version: int) -> dict:
        """ Hide one published Device Config version from consumer-facing fetch/sync/search/
        download without deleting it. Requires the "custom-device-config" account feature. Fails
        if that version isn't published.

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config
        :param int version: The published version to withdraw
        :return: The now-withdrawn version, as a raw dict
        :rtype: dict
        """
        pass

    @abstractmethod
    def republish_device_config(self, account_key: str, name: str, version: int) -> dict:
        """ Reverse a withdraw. Requires the "custom-device-config" account feature. Idempotent -
        succeeds even if the version wasn't withdrawn.

        :param str account_key: The unique key of the account
        :param str name: The name of the Device Config
        :param int version: The withdrawn version to republish
        :return: The now-republished version, as a raw dict
        :rtype: dict
        """
        pass


class InMotionActivityConfig(ABC):
    @abstractmethod
    def find_activity_config(self, key: str) -> ActivityConfigModel:
        """ Retrieve the complete activity configuration (QC, Processing, Custom Data, and History)

        :param str key: The unique key of the activity
        :return: The full activity configuration
        :rtype: ActivityConfigModel
        """
        pass

    @abstractmethod
    def update_qc_config(self, key: str, qc_update: ActivityConfigQCUpdateModel) -> ActivityConfigModel:
        """ Replace the Quality Control section of an activity's configuration

        :param str key: The unique key of the activity
        :param ActivityConfigQCUpdateModel qc_update: The replacement QC configuration
        :return: The updated full activity configuration
        :rtype: ActivityConfigModel
        """
        pass

    @abstractmethod
    def update_processing_config(self, key: str, processing_update: ActivityConfigProcessingUpdateModel) -> ActivityConfigModel:
        """ Replace the Processing section of an activity's configuration

        :param str key: The unique key of the activity
        :param ActivityConfigProcessingUpdateModel processing_update: The replacement processing configuration
        :return: The updated full activity configuration
        :rtype: ActivityConfigModel
        """
        pass

    @abstractmethod
    def update_custom_data_config(self, key: str, custom_data_update: ActivityConfigCustomDataUpdateModel) -> ActivityConfigModel:
        """ Replace the Custom Data section of an activity's configuration

        :param str key: The unique key of the activity
        :param ActivityConfigCustomDataUpdateModel custom_data_update: The replacement custom data entries
        :return: The updated full activity configuration
        :rtype: ActivityConfigModel
        """
        pass

    @abstractmethod
    def delete_activity_config(self, key: str) -> ActivityConfigDeleteResponseModel:
        """ Delete the entire activity configuration for an activity

        :param str key: The unique key of the activity
        :return: The result of the delete operation
        :rtype: ActivityConfigDeleteResponseModel
        """
        pass

    @abstractmethod
    def detect_bad_periods(self, key: str, request: ActivityConfigBadPeriodDetectRequestModel) -> ActivityConfigBadPeriodDetectResultModel:
        """ Run GPS-spike analysis on a track activity's raw data to detect candidate bad-time periods

        :param str key: The unique key of the (track) activity
        :param ActivityConfigBadPeriodDetectRequestModel request: An optional time window to constrain detection
        :return: The detected candidate bad periods
        :rtype: ActivityConfigBadPeriodDetectResultModel
        """
        pass

    @abstractmethod
    def merge_bad_periods(self, key: str, request: ActivityConfigBadPeriodMergeRequestModel) -> ActivityConfigBadPeriodMergeResultModel:
        """ Merge bad periods into the Quality Control section of an activity's configuration

        :param str key: The unique key of the activity
        :param ActivityConfigBadPeriodMergeRequestModel request: The periods to merge, and whether this is a dry run
        :return: The resulting QC config YAML and merge metadata
        :rtype: ActivityConfigBadPeriodMergeResultModel
        """
        pass

    @abstractmethod
    def generate_qc_regions(self, key: str, request: ActivityConfigQCRegionGenerateRequestModel) -> ActivityConfigQCRegionGenerateResultModel:
        """ Analyze an activity's raw data and generate candidate, labelled QC regions

        :param str key: The unique key of the activity
        :param ActivityConfigQCRegionGenerateRequestModel request: An optional time window to constrain detection
        :return: The generated candidate QC regions
        :rtype: ActivityConfigQCRegionGenerateResultModel
        """
        pass


class InMotionDevKeys(ABC):
    @abstractmethod
    def find_dev_keys(self, account_key: str) -> list[AccountDevKeyModel]:
        """ Retrieve the developer keys associated with an account

        :param str account_key: The unique key of the account
        :return: The account's developer keys
        :rtype: list[AccountDevKeyModel]
        """
        pass

    @abstractmethod
    def create_dev_key(self, account_key: str, creator: AccountDevKeyCreatorModel) -> AccountDevKeyModel:
        """ Create a new developer key for an account

        :param str account_key: The unique key of the account
        :param AccountDevKeyCreatorModel creator: The definition of the developer key to create
        :return: The created developer key
        :rtype: AccountDevKeyModel
        """
        pass

    @abstractmethod
    def update_dev_key(self, account_key: str, dev_key: str, updator: AccountDevKeyUpdatorModel) -> AccountDevKeyModel:
        """ Update an existing developer key

        :param str account_key: The unique key of the account
        :param str dev_key: The developer key to update
        :param AccountDevKeyUpdatorModel updator: The updated fields for the developer key
        :return: The updated developer key
        :rtype: AccountDevKeyModel
        """
        pass

    @abstractmethod
    def delete_dev_key(self, account_key: str, dev_key: str) -> AccountDevKeyResponseModel:
        """ Delete a developer key from an account

        :param str account_key: The unique key of the account
        :param str dev_key: The developer key to delete
        :return: The result of the delete operation
        :rtype: AccountDevKeyResponseModel
        """
        pass

    @abstractmethod
    def find_dev_key(self, account_key: str, dev_key: str) -> AccountDevKeyModel:
        """ Find a specific developer key belonging to an account

        :param str account_key: The unique key of the account
        :param str dev_key: The developer key to retrieve
        :return: The developer key
        :rtype: AccountDevKeyModel
        """
        pass


class InMotionApiKeys(ABC):
    @abstractmethod
    def find_api_keys(self, account_key: str) -> list[AccountAPIKeyModel]:
        """ Retrieve the API keys associated with an account

        :param str account_key: The unique key of the account
        :return: The account's API keys
        :rtype: list[AccountAPIKeyModel]
        """
        pass

    @abstractmethod
    def create_api_key(self, account_key: str, creator: AccountAPIKeyCreatorModel) -> AccountAPIKeyModel:
        """ Create a new API key for an account

        :param str account_key: The unique key of the account
        :param AccountAPIKeyCreatorModel creator: The definition of the API key to create
        :return: The created API key
        :rtype: AccountAPIKeyModel
        """
        pass

    @abstractmethod
    def update_api_key(self, account_key: str, api_key: str, updator: AccountAPIKeyUpdatorModel) -> AccountAPIKeyModel:
        """ Update an existing API key

        :param str account_key: The unique key of the account
        :param str api_key: The API key to update
        :param AccountAPIKeyUpdatorModel updator: The updated fields for the API key
        :return: The updated API key
        :rtype: AccountAPIKeyModel
        """
        pass

    @abstractmethod
    def delete_api_key(self, account_key: str, api_key: str) -> AccountAPIKeyResponseModel:
        """ Delete an API key from an account

        :param str account_key: The unique key of the account
        :param str api_key: The API key to delete
        :return: The result of the delete operation
        :rtype: AccountAPIKeyResponseModel
        """
        pass

    @abstractmethod
    def find_api_key(self, account_key: str, api_key: str) -> AccountAPIKeyModel:
        """ Find a specific API key belonging to an account

        :param str account_key: The unique key of the account
        :param str api_key: The API key to retrieve
        :return: The API key
        :rtype: AccountAPIKeyModel
        """
        pass


class InMotionUser(ABC):
    @abstractmethod
    def create_user_against_account(self, account_key: str, privilege_label: str, registration: UserRegistrationModel) -> AccountUserSummaryModel:
        """ Register a new user and grant them a privilege level against an account

        :param str account_key: The unique key of the account to register the user against
        :param str privilege_label: The privilege level to grant ('view', 'contribute', or 'admin';
            any other value is treated as 'view' by the server)
        :param UserRegistrationModel registration: The definition of the user to create
        :return: A summary of the newly created and registered user
        :rtype: AccountUserSummaryModel
        """
        pass

    @abstractmethod
    def request_password_reset(self, request: UserPasswordRequestModel) -> MessageResponseModel:
        """ Request a password reset email be sent to a user

        :param UserPasswordRequestModel request: The username or email address of the user
        :return: A confirmation message
        :rtype: MessageResponseModel
        """
        pass

    @abstractmethod
    def find_user_attributes(self) -> UserAttributesModel:
        """ Retrieve the attributes of the currently authenticated user

        :return: The authenticated user's attributes
        :rtype: UserAttributesModel
        """
        pass

    @abstractmethod
    def update_user_attributes(self, attributes: UserAttributesModel) -> dict:
        """ Update the attributes of the currently authenticated user

        :param UserAttributesModel attributes: The updated attributes
        :return: A raw confirmation message from the server (not a re-fetch of the attributes)
        :rtype: dict
        """
        pass

    @abstractmethod
    def unregister_from_account(self, account_key: str) -> UserUnregisteredResponseModel:
        """ Unregister the currently authenticated user from an account

        :param str account_key: The unique key of the account to unregister from
        :return: The result of the unregister operation
        :rtype: UserUnregisteredResponseModel
        """
        pass

    @abstractmethod
    def create_otc(self) -> OTCModel:
        """ Create a one-time code (OTC) key pair for the authenticated user, used to support
        device pairing/bootstrap flows. Requires a developer key, which is used to encrypt the
        returned private key.

        :return: The new one-time code's public/private key pair
        :rtype: OTCModel
        """
        pass

    @abstractmethod
    def find_mfa_status(self) -> MfaStatusModel:
        """ Retrieve MFA enrollment status (enabled, method, enrolled-at) for the authenticated user

        :return: The authenticated user's MFA status
        :rtype: MfaStatusModel
        """
        pass

    @abstractmethod
    def enroll_mfa(self, request: MfaEnrollRequestModel) -> MfaStatusModel:
        """ Begin EMAIL MFA enrollment for the authenticated user's own account: requires
        re-entering the current password, then emails a live code. MFA does not activate yet -
        follow with confirm_mfa_email. TOTP/SMS are rejected here - use begin_totp_enrollment
        instead.

        :param MfaEnrollRequestModel request: The method to enroll in and the current password
        :return: The user's MFA status (still not enabled)
        :rtype: MfaStatusModel
        """
        pass

    @abstractmethod
    def confirm_mfa_email(self, request: TotpConfirmRequestModel) -> MfaStatusModel:
        """ Confirm a pending EMAIL enrollment (from enroll_mfa) with the live code just emailed
        to the account. Activates MFA (method EMAIL) only on success.

        :param TotpConfirmRequestModel request: The code that was emailed
        :return: The user's MFA status, now enabled if the code was valid
        :rtype: MfaStatusModel
        """
        pass

    @abstractmethod
    def begin_totp_enrollment(self, request: TotpEnrollBeginRequestModel) -> TotpEnrollmentBeginResultModel:
        """ Generate a new TOTP secret and backup/recovery codes for the authenticated user's own
        account. Does not activate MFA yet - follow with confirm_totp_enrollment. Requires
        re-entering the current password. `backupCodes` are returned in plaintext exactly once.

        :param TotpEnrollBeginRequestModel request: The current password
        :return: The new TOTP secret/QR URI/backup codes
        :rtype: TotpEnrollmentBeginResultModel
        """
        pass

    @abstractmethod
    def confirm_totp_enrollment(self, request: TotpConfirmRequestModel) -> MfaStatusModel:
        """ Confirm a pending TOTP enrollment (from begin_totp_enrollment) with a live code from
        the authenticator app just configured. Activates MFA (method TOTP) only on success.

        :param TotpConfirmRequestModel request: The code from the authenticator app
        :return: The user's MFA status, now enabled if the code was valid
        :rtype: MfaStatusModel
        """
        pass

    @abstractmethod
    def regenerate_totp_backup_codes(self, request: TotpBackupCodesRegenerateRequestModel) -> MfaBackupCodesModel:
        """ Regenerate the authenticated user's TOTP backup/recovery codes, invalidating the
        previous set entirely. Requires re-entering the current password, and that TOTP is
        currently the account's enabled MFA method.

        :param TotpBackupCodesRegenerateRequestModel request: The current password
        :return: The new set of backup/recovery codes, plaintext, shown exactly once
        :rtype: MfaBackupCodesModel
        """
        pass

    @abstractmethod
    def disable_mfa(self, request: MfaDisableRequestModel) -> MfaStatusModel:
        """ Disable one MFA method for the caller's own account (not all of them at once). Requires
        re-entering the current password. If it was the last enrolled method, MFA is turned off overall.

        :param MfaDisableRequestModel request: The method to disable and the current password
        :return: The user's MFA status after the method was disabled
        :rtype: MfaStatusModel
        """
        pass

    @abstractmethod
    def set_preferred_mfa_method(self, request: MfaPreferredMethodRequestModel) -> MfaStatusModel:
        """ Choose which already-enrolled MFA method is challenged at login, overriding the
        TOTP-then-EMAIL default. Rejected (400) if the method isn't currently enrolled.

        :param MfaPreferredMethodRequestModel request: The method to prefer
        :return: The user's MFA status, with the new `preferredMethod`
        :rtype: MfaStatusModel
        """
        pass

    @abstractmethod
    def find_friend_invite(self, token: str) -> FriendInviteInfoModel:
        """ Look up a friend-invite's sign-up prefill details. Public - the invitee has no inMotion
        identity yet. Fails (404) if the token is invalid, expired, revoked or already accepted.

        :param str token: The invite's token
        :return: The account and inviter the invite is from, and the email it was issued to
        :rtype: FriendInviteInfoModel
        """
        pass

    @abstractmethod
    def accept_friend_invite(self, token: str, registration: UserRegistrationModel) -> AccountUserSummaryModel:
        """ Accept a friend-invite: creates the invitee's user and attaches it to the inviting account at
        a fixed low-privilege tier. Public. The registration's email is ignored - the invite's own is used.

        :param str token: The invite's token
        :param UserRegistrationModel registration: The new user's registration details
        :return: The created user, as a member of the inviting account
        :rtype: AccountUserSummaryModel
        """
        pass

    @abstractmethod
    def find_avatar(self) -> bytes:
        """ The image the user uploaded as their avatar (`image/png` or `image/svg+xml`).

        :return: The image bytes
        """
        pass

    @abstractmethod
    def upload_avatar(self, image: bytes, content_type: str = 'image/png') -> dict:
        """ Replace the avatar with a PNG, JPEG or SVG of up to 256 KB. A raster image is redrawn as a PNG of at most 256 x 256; an SVG is kept only if it holds plain drawing elements.

        :param bytes image: The image
        :param str content_type: `image/png`, `image/jpeg` or `image/svg+xml`
        :return: An empty object
        """
        pass

    @abstractmethod
    def delete_avatar(self) -> dict:
        """ Remove the uploaded avatar.

        :return: An empty object
        """
        pass


class InMotionUpload(ABC):
    @abstractmethod
    def upload_file(self, account: str, file_path: str, content_type: str = 'application/octet-stream') -> dict[str, UploadMetadataModel]:
        """ Upload a file to the nominated account using a multipart form

        :param str account: The unique key of the account to upload the file to
        :param str file_path: The path to the local file to upload
        :param str content_type: The MIME type to declare for the uploaded file
        :return: A map of the new upload's uuid to its metadata (one entry per uploaded file)
        :rtype: dict[str, UploadMetadataModel]
        """
        pass

    @abstractmethod
    def find_upload_metadata(self, uuid: str) -> UploadMetadataModel:
        """ Retrieve the metadata for a specific file upload

        :param str uuid: The unique identifier for the upload
        :return: The upload's metadata
        :rtype: UploadMetadataModel
        """
        pass

    @abstractmethod
    def update_upload_metadata(self, uuid: str, change: UploadMetadataChangeCommandModel) -> dict[str, UploadMetadataModel]:
        """ Update the metadata (mime type, nature, attributes) for a specific file upload

        :param str uuid: The unique identifier for the upload
        :param UploadMetadataChangeCommandModel change: The metadata changes to apply
        :return: A single-entry map of the upload's uuid to its updated metadata
        :rtype: dict[str, UploadMetadataModel]
        """
        pass

    @abstractmethod
    def find_upload_preview(self, uuid: str, nature: str) -> dict:
        """ Retrieve a preview of an uploaded file's data, interpreted according to the given nature

        :param str uuid: The unique identifier for the upload
        :param str nature: The nature to interpret the upload as (e.g. 'track', 'route', 'coverage')
        :return: A raw dict with 'success' and 'preview' keys - the preview shape is nature-dependent
        :rtype: dict
        """
        pass

    @abstractmethod
    def process_upload(self, uuid: str) -> dict[str, UploadMetadataModel]:
        """ Commit/process an uploaded file into inMotion, based on its assigned nature

        :param str uuid: The unique identifier for the upload
        :return: A single-entry map of the upload's uuid to its updated metadata
        :rtype: dict[str, UploadMetadataModel]
        """
        pass

    @abstractmethod
    def cancel_upload(self, uuid: str) -> bool:
        """ Cancel an in-progress upload, removing its tracked state

        :param str uuid: The unique identifier for the upload
        :return: True if the upload was successfully cancelled
        :rtype: bool
        """
        pass

    @abstractmethod
    def delete_upload(self, uuid: str) -> bool:
        """ Delete an upload's tracked state

        :param str uuid: The unique identifier for the upload
        :return: True if the upload was successfully deleted
        :rtype: bool
        """
        pass

    @abstractmethod
    def find_uploads(self, account: str) -> dict[str, UploadMetadataModel]:
        """ Retrieve all tracked uploads for an account

        :param str account: The unique key of the account
        :return: A map of upload uuid to its metadata
        :rtype: dict[str, UploadMetadataModel]
        """
        pass

    @abstractmethod
    def upload_diagnostics(self, account: str, file_path: str, content_type: str = 'application/octet-stream') -> list[str]:
        """ Upload a diagnostics file (e.g. a crash log or device dump) for a specific account,
        stored server-side without going through the tracked-upload/process pipeline

        :param str account: The unique key of the account to upload the file to
        :param str file_path: The path to the local file to upload
        :param str content_type: The MIME type to declare for the uploaded file
        :return: The server-assigned filename(s) the diagnostics file was stored under
        :rtype: list[str]
        """
        pass


class InMotionFolio(ABC):
    """ Folio management: a tree-structured document attached to an account - a versioned root
    plus an arbitrary tree of named sections, each holding items that are either inline
    structured text or references to an Activity, DataStream, or another Folio. """

    @abstractmethod
    def create_folio(self, folio: FolioModel) -> FolioDetailsModel:
        """ Create a new, top-level, account-owned folio

        :param FolioModel folio: The definition of the folio to create. `templateYaml` may be
            supplied to attach a validation template, fixed for the folio's lifetime.
        :return: The created folio's details
        :rtype: FolioDetailsModel
        """
        pass

    @abstractmethod
    def update_folio(self, key: str, folio: FolioModel) -> FolioDetailsModel:
        """ Update a folio's own metadata (name, description, folioType). Does not touch its
        section tree - use the section/item methods below for that.

        :param str key: The unique key of the folio to update
        :param FolioModel folio: The updated definition of the folio
        :return: The updated folio's details
        :rtype: FolioDetailsModel
        """
        pass

    @abstractmethod
    def set_folio_locked(self, key: str, locked: bool) -> FolioDetailsModel:
        """ Lock or unlock a folio against further Contributor edits, independent of how it was
        created. Any Contributor (or above) may call this at any time, regardless of the folio's
        current locked state - unlike update_folio, this is never blocked by the folio being
        locked or API-created.

        :param str key: The unique key of the folio
        :param bool locked: True to lock, False to unlock
        :return: The folio's details, with its updated locked state
        :rtype: FolioDetailsModel
        """
        pass

    @abstractmethod
    def find_folio(self, key: str) -> FolioDetailsModel:
        """ Find a folio by its unique key, including its full section tree

        :param str key: The unique key of the folio
        :return: The folio's details
        :rtype: FolioDetailsModel
        """
        pass

    @abstractmethod
    def delete_folio(self, key: str) -> None:
        """ Delete a folio by its unique key, along with its entire section tree

        :param str key: The unique key of the folio to delete
        """
        pass

    @abstractmethod
    def find_folios(self, account_key: str, name: Optional[str] = None, folio_type: Optional[str] = None) -> list[FolioSummaryModel]:
        """ List folio summaries for an account, optionally filtered by name and/or folio type

        :param str account_key: The unique key of the account
        :param Optional[str] name: An optional name to filter by
        :param Optional[str] folio_type: An optional folio type to filter by
        :return: The matching folio summaries
        :rtype: list[FolioSummaryModel]
        """
        pass

    @abstractmethod
    def find_folios_by_reference(self, account_key: str, ref_key: str) -> list[FolioSummaryModel]:
        """ List folio summaries for an account that contain at least one item (Activity,
        DataStream, or Folio reference) pointing at the given key

        :param str account_key: The unique key of the account
        :param str ref_key: The key of the referenced Activity, DataStream, or Folio
        :return: The matching folio summaries
        :rtype: list[FolioSummaryModel]
        """
        pass

    @abstractmethod
    def find_section(self, key: str, path: Optional[str] = None, deep: bool = False) -> FolioRootModel | FolioSectionModel:
        """ Find the root or a named section of a folio's tree, addressed by `path`

        :param str key: The unique key of the folio
        :param Optional[str] path: "/"-separated section path from the root, e.g.
            "Eye Tests/2026-08-04". Omitted or empty addresses the root.
        :param bool deep: If True, include the full subtree beneath the addressed section, not
            just its immediate children
        :return: The root (if `path` addresses it) or the section at `path`
        :rtype: FolioRootModel | FolioSectionModel
        """
        pass

    @abstractmethod
    def create_section(self, key: str, section: FolioSectionCreateModel, path: Optional[str] = None) -> None:
        """ Add a new named section as a child of the section (or root) addressed by `path`

        :param str key: The unique key of the folio
        :param FolioSectionCreateModel section: The definition of the section to create
        :param Optional[str] path: "/"-separated parent section path from the root. Omitted or
            empty adds the new section directly beneath the root.
        """
        pass

    @abstractmethod
    def update_section(self, key: str, section: FolioSectionUpdateModel, path: Optional[str] = None) -> None:
        """ Update the section (or root) addressed by `path`. Only the fields supplied on
        `section` change; omitted fields are left as-is.

        :param str key: The unique key of the folio
        :param FolioSectionUpdateModel section: The fields to update
        :param Optional[str] path: "/"-separated section path from the root. Omitted or empty
            addresses the root.
        """
        pass

    @abstractmethod
    def delete_section(self, key: str, path: Optional[str] = None, cascade: bool = False) -> None:
        """ Delete the section addressed by `path` (the root itself cannot be deleted this way -
        use delete_folio instead)

        :param str key: The unique key of the folio
        :param Optional[str] path: "/"-separated section path from the root
        :param bool cascade: If True, delete the section's contents (sub-sections and items)
            along with it - otherwise fails if the section has children
        """
        pass

    @abstractmethod
    def add_items(self, key: str, items: list[FolioItemModel], path: Optional[str] = None) -> None:
        """ Add one or more items to the section (or root) addressed by `path`

        :param str key: The unique key of the folio
        :param list[FolioItemModel] items: The items to add - each item's `kind` selects its shape
        :param Optional[str] path: "/"-separated section path from the root. Omitted or empty
            addresses the root.
        """
        pass

    @abstractmethod
    def delete_items(self, key: str, item_names: list[str], path: Optional[str] = None, cascade: bool = False) -> None:
        """ Delete one or more named items from the section (or root) addressed by `path`

        :param str key: The unique key of the folio
        :param list[str] item_names: The names of the items to delete
        :param Optional[str] path: "/"-separated section path from the root. Omitted or empty
            addresses the root.
        :param bool cascade: If True, and an item is an owned reference (Activity/DataStream/
            Folio), also delete the referenced entity
        """
        pass

    @abstractmethod
    def update_item(self, key: str, item_name: str, item: FolioItemModel, path: Optional[str] = None) -> None:
        """ Replace a named item in the section (or root) addressed by `path`

        :param str key: The unique key of the folio
        :param str item_name: The name of the item to replace
        :param FolioItemModel item: The item's replacement definition - `kind` selects its shape
        :param Optional[str] path: "/"-separated section path from the root. Omitted or empty
            addresses the root.
        """
        pass

    @abstractmethod
    def delete_item(self, key: str, item_name: str, path: Optional[str] = None, cascade: bool = False) -> None:
        """ Delete a single named item from the section (or root) addressed by `path`

        :param str key: The unique key of the folio
        :param str item_name: The name of the item to delete
        :param Optional[str] path: "/"-separated section path from the root. Omitted or empty
            addresses the root.
        :param bool cascade: If True, and the item is an owned reference (Activity/DataStream/
            Folio), also delete the referenced entity
        """
        pass

    @abstractmethod
    def validate_folio(self, key: str, path: Optional[str] = None) -> FolioValidationReportModel:
        """ Check the root or section at `path` against the folio's optional template. Never
        fails because the folio doesn't (yet) satisfy it - an empty `issues` list means either
        there's no template, or it's fully satisfied at and below `path`.

        :param str key: The unique key of the folio
        :param Optional[str] path: "/"-separated section path from the root. Omitted or empty
            addresses the root.
        :return: The validation report
        :rtype: FolioValidationReportModel
        """
        pass


class InMotionShape(ABC):
    """ Shape management: a named, classified collection of polygons (which may have holes/
    islands), stored as a single GeoJSON FeatureCollection. Access is gated by a simple
    feature-flag check (an account write privilege plus the "shape-editor" account feature), not
    Folio's role/contributor model. """

    @abstractmethod
    def create_shape(self, shape: ShapeModel) -> ShapeDetailsModel:
        """ Create a new, account-owned shape

        :param ShapeModel shape: The definition of the shape to create
        :return: The created shape's details
        :rtype: ShapeDetailsModel
        """
        pass

    @abstractmethod
    def find_shapes(self, account_key: str, classification: Optional[str] = None) -> list[ShapeSummaryModel]:
        """ List shape summaries for an account, optionally filtered by classification

        :param str account_key: The unique key of the account
        :param Optional[str] classification: An optional classification to filter by
        :return: The matching shape summaries
        :rtype: list[ShapeSummaryModel]
        """
        pass

    @abstractmethod
    def find_shape(self, key: str) -> ShapeDetailsModel:
        """ Find a shape by its unique key, including its full geojson and collection-level
        variables

        :param str key: The unique key of the shape
        :return: The shape's details
        :rtype: ShapeDetailsModel
        """
        pass

    @abstractmethod
    def update_shape(self, key: str, shape: ShapeUpdateModel) -> ShapeDetailsModel:
        """ Update a shape's metadata (name, classification, collection-level variables). Does
        not touch its geometry - use update_shape_geometry for that.

        :param str key: The unique key of the shape to update
        :param ShapeUpdateModel shape: The fields to update
        :return: The updated shape's details
        :rtype: ShapeDetailsModel
        """
        pass

    @abstractmethod
    def update_shape_geometry(self, key: str, geometry: ShapeGeometryModel) -> ShapeDetailsModel:
        """ Replace a shape's geojson only

        :param str key: The unique key of the shape to update
        :param ShapeGeometryModel geometry: The replacement geojson
        :return: The updated shape's details
        :rtype: ShapeDetailsModel
        """
        pass

    @abstractmethod
    def duplicate_shape(self, key: str) -> ShapeDetailsModel:
        """ Copy an existing shape's geometry and metadata into a new, independent shape owned by
        the caller.

        :param str key: The unique key of the shape to duplicate
        :return: The new, duplicated shape's details
        :rtype: ShapeDetailsModel
        """
        pass

    @abstractmethod
    def delete_shape(self, key: str) -> None:
        """ Delete a shape by its unique key

        :param str key: The unique key of the shape to delete
        """
        pass

    @abstractmethod
    def find_model_field_groups(self, key: str) -> list[ModelFieldGroupModel]:
        """ Find a shape's custom classification field values - one field group per active
        classification tag on this shape.

        :param str key: The unique key of the shape
        :return: The shape's active classification field groups
        :rtype: list[ModelFieldGroupModel]
        """
        pass

    @abstractmethod
    def set_model_field_value(self, key: str, request: SetModelFieldValueRequestModel) -> list[ModelFieldGroupModel]:
        """ Set (or, if value is omitted/blank on an optional field, clear) one custom
        classification field's value for one active tag on a shape.

        :param str key: The unique key of the shape
        :param SetModelFieldValueRequestModel request: The field value to set
        :return: The shape's active classification field groups, including the updated value
        :rtype: list[ModelFieldGroupModel]
        """
        pass


class InMotionDatasets(ABC):
    """ Datasets: gridded data such as model output, satellite imagery and drone imagery, held as a data stream with a
    mapping that says how its file is laid out. A dataset is read as a description, as tiles and slices of values, as
    samples at places and times, and as the display config that says how it is first shown.

    Tiles and slices come back parsed from the hyperslab format the API sends. Times are ISO 8601 instants such as
    ``2025-02-10T02:00:00Z``. A variable that does not vary with time takes no ``time``, and one that does needs it.
    """

    @abstractmethod
    def find_datasets(self, account_key: str) -> list[DatasetListingModel]:
        """ List the datasets of an account: the data streams visible to it that have a mapping, by name

        :param str account_key: The key of the account
        :return: The datasets
        :rtype: list[DatasetListingModel]
        """
        pass

    @abstractmethod
    def find_dataset_description(self, key: str) -> DatasetDescriptionModel:
        """ Find what a dataset is: its dimensions, coordinate sets and variables

        :param str key: The key of the data stream that holds the dataset
        :return: The description
        :rtype: DatasetDescriptionModel
        """
        pass

    @abstractmethod
    def update_dataset_properties(self, key: str, properties: DatasetPropertiesModel) -> DatasetListingModel:
        """ Replace a dataset's name, comment, tags, copyright and licence

        :param str key: The key of the data stream that holds the dataset
        :param DatasetPropertiesModel properties: The properties to set
        :return: The dataset as it is now listed
        :rtype: DatasetListingModel
        """
        pass

    @abstractmethod
    def update_dataset_mapping(self, key: str, mapping: str) -> DatasetMappingAppliedModel:
        """ Replace a dataset's mapping. The mapping is checked against the files of the set and refused, with each thing
        wrong at its path, if it does not agree with them

        :param str key: The key of the data stream that holds the dataset
        :param str mapping: The mapping, as YAML text
        :return: The version stored and the description it gives
        :rtype: DatasetMappingAppliedModel
        """
        pass

    @abstractmethod
    def find_dataset_tile(self, key: str, variable: str, z: int, x: int, y: int, time: Optional[str] = None,
                          level: Optional[int] = None) -> Hyperslab:
        """ Find one tile of a variable, on the web map grid (EPSG:3857) at zoom ``z``, as unstyled values

        :param str key: The key of the data stream that holds the dataset
        :param str variable: The name of the variable in the mapping
        :param int z: The zoom of the tile
        :param int x: The column of the tile
        :param int y: The row of the tile
        :param Optional[str] time: The instant the tile is for, of a variable that varies with time
        :param Optional[int] level: The index of the level, of a variable with a vertical. The surface by default
        :return: The values of the tile
        :rtype: Hyperslab
        """
        pass

    @abstractmethod
    def find_dataset_range(self, key: str, variable: str, time: Optional[str] = None,
                           level: Optional[int] = None) -> DatasetRangeModel:
        """ Find the range colours run between where none is chosen: the 2nd to the 98th percentile of the variable over
        the dataset's extent

        :param str key: The key of the data stream that holds the dataset
        :param str variable: The name of the variable in the mapping
        :param Optional[str] time: The instant, of a variable that varies with time
        :param Optional[int] level: The index of the level, of a variable with a vertical
        :return: The low and high of the range
        :rtype: DatasetRangeModel
        """
        pass

    @abstractmethod
    def find_dataset_edges(self, key: str, variable: str, z: int, x: int, y: int) -> DatasetEdgesModel:
        """ Find the edges of the cells that cross a tile, to draw the grid of a dataset

        :param str key: The key of the data stream that holds the dataset
        :param str variable: The name of the variable in the mapping
        :param int z: The zoom of the tile
        :param int x: The column of the tile
        :param int y: The row of the tile
        :return: The lines, or none and ``tooMany`` where the tile holds too many nodes to draw
        :rtype: DatasetEdgesModel
        """
        pass

    @abstractmethod
    def find_dataset_slice(self, key: str, variable: str, time: Optional[str] = None, level: Optional[int] = None,
                           start: Optional[str] = None, count: Optional[str] = None,
                           stride: Optional[str] = None) -> Hyperslab:
        """ Find a window of a variable in the dataset's own grid, as values

        :param str key: The key of the data stream that holds the dataset
        :param str variable: The name of the variable in the mapping
        :param Optional[str] time: The instant the slice is for, of a variable that varies with time
        :param Optional[int] level: The index of the level, of a variable with a vertical
        :param Optional[str] start: The first row and column of the window. The origin by default
        :param Optional[str] count: The number of rows and columns to take. To the end of the grid by default
        :param Optional[str] stride: The step between rows and between columns. One by default
        :return: The values of the window
        :rtype: Hyperslab
        """
        pass

    @abstractmethod
    def sample_dataset(self, key: str, request: DatasetSampleRequestModel) -> DatasetSampleResultModel:
        """ Sample a variable at places and times, such as those of a Site or a Track. Point values are interpolated
        across the cell and between the two records either side of the time, with no extrapolation. Give an ``observed``
        value with a position to get the comparison of the dataset with the observations in ``comparison``. A request
        over the cost limit is refused with the largest window or batch that is allowed, and is never truncated

        :param str key: The key of the data stream that holds the dataset
        :param DatasetSampleRequestModel request: The variable and the positions
        :return: The samples, in the order of the positions
        :rtype: DatasetSampleResultModel
        """
        pass

    @abstractmethod
    def find_dataset_display(self, key: str) -> DatasetDisplayModel:
        """ Find how a dataset is shown: the overrides by variable and how it is first shown on a map

        :param str key: The key of the data stream that holds the dataset
        :return: The display config
        :rtype: DatasetDisplayModel
        """
        pass

    @abstractmethod
    def update_dataset_display(self, key: str, display: str) -> DatasetDisplayModel:
        """ Replace how a dataset is shown. The display is checked against the mapping and refused, with each thing wrong
        at its path, if it does not agree with it

        :param str key: The key of the data stream that holds the dataset
        :param str display: The display config, as YAML (or JSON) text, with keys such as ``fill_mode`` and ``axis_range``
        :return: The display as stored
        :rtype: DatasetDisplayModel
        """
        pass

    @abstractmethod
    def find_dataset_profiles(self, key: str, bbox: Optional[str] = None, time_from: Optional[str] = None,
                              time_to: Optional[str] = None, limit: Optional[int] = None) -> DatasetProfileListModel:
        """ List the profiles of a profile collection by time, with where and when each was made. A profile is named by
        its index, which is its position in the source.

        :param str key: The key of the data stream that holds the dataset
        :param Optional[str] bbox: Only the profiles in this box, as ``west,south,east,north`` in degrees. A box with east less than west crosses the antimeridian
        :param Optional[str] time_from: Only the profiles made at or after this instant, such as ``2025-02-10T02:00:00Z``
        :param Optional[str] time_to: Only the profiles made at or before this instant
        :param Optional[int] limit: The most profiles to list, and at most 20000
        :return: The profiles, how many match, and whether the list was cut short
        :rtype: DatasetProfileListModel
        """
        pass

    @abstractmethod
    def find_dataset_profile(self, key: str, profile: int, variables: Optional[list[str]] = None) -> DatasetProfileDataModel:
        """ Find the levels of a profile of a profile collection, and its values of each variable at them

        :param str key: The key of the data stream that holds the dataset
        :param int profile: The index of the profile
        :param Optional[list[str]] variables: The variables to read, or all of them when none are named
        :return: The profile with its levels and values
        :rtype: DatasetProfileDataModel
        """
        pass

    @abstractmethod
    def find_dataset_transects(self, key: str, gap_hours: Optional[float] = None,
                               gap_km: Optional[float] = None) -> DatasetTransectListModel:
        """ Find the lines the profiles of a profile collection make. Profiles made one after another, each soon after
        and near the one before, are a line, numbered from 0 in time order.

        :param str key: The key of the data stream that holds the dataset
        :param Optional[float] gap_hours: The longest time between profiles of a line, in hours. By default from the spacing of the profiles, between 12 and 72
        :param Optional[float] gap_km: The furthest apart profiles of a line are, in kilometres. By default from the spacing of the profiles, between 30 and 300
        :return: The lines
        :rtype: DatasetTransectListModel
        """
        pass

    @abstractmethod
    def find_dataset_transect_section(self, key: str, transect: int, variables: Optional[list[str]] = None,
                                      gap_hours: Optional[float] = None,
                                      gap_km: Optional[float] = None) -> DatasetTransectSectionModel:
        """ Find the values down each profile of a transect, in the order along it, for a section by distance and depth

        :param str key: The key of the data stream that holds the dataset
        :param int transect: The number of the line, from 0
        :param Optional[list[str]] variables: The variables to read, or all of them when none are named
        :param Optional[float] gap_hours: As for :meth:`find_dataset_transects`, so that the line is the same one
        :param Optional[float] gap_km: As for :meth:`find_dataset_transects`
        :return: The line and the profiles along it
        :rtype: DatasetTransectSectionModel
        """
        pass

    @abstractmethod
    def find_dataset_members(self, key: str) -> DatasetSetModel:
        """ Find the files of a dataset's set in order along time, and the gaps between them

        :param str key: The key of the data stream that holds the dataset
        :return: The members, the gaps and the rule for members that share time
        :rtype: DatasetSetModel
        """
        pass

    @abstractmethod
    def add_dataset_member(self, key: str, data_uuid: str) -> DatasetMemberModel:
        """ Add a file, already copied to the managed file area under its data uuid, as the next member of a dataset's set.
        The file must agree with the first member apart from time, and its stamps must not overlap a member's unless the
        time coordinate set allows it. A member is never edited, so a replacement is a new member. Refused with the reasons
        when the file cannot join, or is already a member

        :param str key: The key of the data stream that holds the dataset
        :param str data_uuid: The data uuid the file was placed under
        :return: The member that was added
        :rtype: DatasetMemberModel
        """
        pass

    @abstractmethod
    def verify_dataset_members(self, key: str, data_uuid: Optional[str] = None) -> DatasetSetModel:
        """ Check the files of a dataset's set against the size and SHA-256 registered. A file that differs is marked
        ``changed`` and one that is gone ``missing``

        :param str key: The key of the data stream that holds the dataset
        :param Optional[str] data_uuid: Check this member only. All members by default
        :return: The members with their state
        :rtype: DatasetSetModel
        """
        pass

    @abstractmethod
    def find_dataset_surface(self, key: str, triangles: Optional[int] = None, frame: Optional[str] = None, window: Optional[str] = None) -> bytes:
        """ The triangles of a surface dataset (a mesh whose nodes have heights), as bytes: a length-prefixed JSON header, then the nodes and triangles.

        :param str key: The dataset
        :param Optional[int] triangles: The most triangles to send
        :param Optional[str] frame: The frame to send it in
        :param Optional[str] window: The window to send
        :return: The surface bytes
        """
        pass

    @abstractmethod
    def place_in_dataset_surface(self, key: str, request: DatasetPlaceRequestModel, window: Optional[str] = None) -> DatasetPlacedModel:
        """ Where longitudes and latitudes fall in the frame a surface is sent in, in metres east and north of its centre.

        :param str key: The dataset
        :param DatasetPlaceRequestModel request: The places
        :param Optional[str] window: The window of the surface
        :return: East and north of each place
        """
        pass

    @abstractmethod
    def find_dataset_relief(self, key: str, layer: Optional[str] = None, variable: Optional[str] = None, cells: Optional[int] = None, window: Optional[str] = None, time: Optional[str] = None, run: Optional[int] = None) -> bytes:
        """ A layer of heights over a surface, taken from another dataset of the account, as bytes.

        :param str key: The surface dataset
        :param Optional[str] layer: The dataset of heights
        :param Optional[str] variable: Its variable
        :param Optional[int] cells: The cells across
        :param Optional[str] window: The window
        :param Optional[str] time: The time
        :param Optional[int] run: The run
        :return: The relief bytes
        """
        pass

    @abstractmethod
    def find_dataset_positions(self, key: str, variable: str, run: Optional[int] = None) -> bytes:
        """ The x and y of every node of the grid a variable is on, as big-endian bytes.

        :param str key: The dataset
        :param str variable: The variable
        :param Optional[int] run: The run
        :return: The node positions
        """
        pass

    @abstractmethod
    def find_dataset_collection(self, key: str) -> DatasetCollectionModel:
        """ The files read in place for a dataset.

        :param str key: The dataset
        :return: The collection
        """
        pass

    @abstractmethod
    def set_dataset_collection(self, key: str, collection: DatasetCollectionModel) -> DatasetCollectionModel:
        """ Read the files of a dataset in place, by directory and name pattern.

        :param str key: The dataset
        :param DatasetCollectionModel collection: The directory and pattern
        :return: The collection as read
        """
        pass

    @abstractmethod
    def delete_dataset_collection(self, key: str) -> dict:
        """ Stop reading the files of a dataset in place.

        :param str key: The dataset
        :return: An empty object
        """
        pass


class InMotionExplorer(ABC):
    """ The Explorer catalog: the Tracks, Sites, shapes, rasters and grids of every account the caller may read, found by
    kind, category, place, time or text. Leaving ``scope`` out resolves to every account the caller can access whose
    subscription includes Explore. Times are milliseconds since the epoch and a place is a bounding box in degrees.
    """

    @abstractmethod
    def find_catalog(self, scope: Optional[list[str]] = None, kinds: Optional[list[str]] = None,
                     categories: Optional[list[str]] = None, exact_categories: bool = False,
                     profiles: Optional[list[str]] = None, text: Optional[str] = None,
                     bbox: Optional[ExplorerBBoxModel] = None, time_from: Optional[int] = None,
                     time_to: Optional[int] = None, limit: Optional[int] = None, cursor: Optional[str] = None,
                     ids: Optional[list[str]] = None, tags: Optional[list[str]] = None) -> ExplorerCatalogModel:
        """ Find the layers that match, newest first, with the counts of each kind, category and profile among them. A
        page holds at most 500 layers; ``nextCursor`` fetches the next

        :param Optional[list[str]] scope: The accounts to look in
        :param Optional[list[str]] kinds: Keep layers of these kinds: ``site``, ``track``, ``shape``, ``raster``, ``grid``, ``mesh``
        :param Optional[list[str]] categories: Keep layers in these categories and those beneath them
        :param bool exact_categories: Keep only the layers in exactly the given categories
        :param Optional[list[str]] profiles: Keep layers of these profiles
        :param Optional[str] text: Text found in a layer's name or category, ignoring case
        :param Optional[ExplorerBBoxModel] bbox: Keep layers whose envelope meets this region
        :param Optional[int] time_from: Keep layers that reach this time, in milliseconds
        :param Optional[int] time_to: Keep layers that start by this time, in milliseconds
        :param Optional[int] limit: The most layers to return
        :param Optional[str] cursor: The ``nextCursor`` of the previous page
        :param Optional[list[str]] ids: Keep only the layers with these identifiers
        :param Optional[list[str]] tags: Keep layers that carry any of these tags
        :return: A page of the catalog
        :rtype: ExplorerCatalogModel
        """
        pass

    @abstractmethod
    def find_clusters(self, cell: float, scope: Optional[list[str]] = None, kinds: Optional[list[str]] = None,
                      categories: Optional[list[str]] = None, exact_categories: bool = False,
                      profiles: Optional[list[str]] = None, text: Optional[str] = None,
                      bbox: Optional[ExplorerBBoxModel] = None, time_from: Optional[int] = None,
                      time_to: Optional[int] = None, ids: Optional[list[str]] = None,
                      tags: Optional[list[str]] = None) -> list[ExplorerClusterModel]:
        """ Find the matching layers grouped into the cells of a grid

        :param float cell: The width and height of a cell, in degrees (between 0.00001 and 90)
        :return: The cells that hold layers
        :rtype: list[ExplorerClusterModel]
        """
        pass

    @abstractmethod
    def find_time_profile(self, buckets: Optional[int] = None, scope: Optional[list[str]] = None,
                          kinds: Optional[list[str]] = None, categories: Optional[list[str]] = None,
                          exact_categories: bool = False, profiles: Optional[list[str]] = None,
                          text: Optional[str] = None, bbox: Optional[ExplorerBBoxModel] = None,
                          ids: Optional[list[str]] = None, tags: Optional[list[str]] = None) -> ExplorerTimeProfileModel:
        """ Find all the time the matching layers cover, and how many end in each of ``buckets`` equal slices of it

        :param Optional[int] buckets: Slices of the time covered (default 60, at most 240)
        :return: The time covered and the counts
        :rtype: ExplorerTimeProfileModel
        """
        pass


class InMotionShapeGenerator(ABC):
    """ Shape generator management: a rules-based geometry generator (Shape Editor v2). Its
    identity is its rules (type/params), not a piece of geometry - see `commit_shape_generator`
    for snapshotting its output into an independent Shape. Access is gated the same way as
    Shape. """

    @abstractmethod
    def create_shape_generator(self, generator: ShapeGeneratorModel) -> ShapeGeneratorDetailsModel:
        """ Create a new, account-owned shape generator

        :param ShapeGeneratorModel generator: The definition of the shape generator to create
        :return: The created shape generator's details
        :rtype: ShapeGeneratorDetailsModel
        """
        pass

    @abstractmethod
    def find_shape_generators(self, account_key: str) -> list[ShapeGeneratorSummaryModel]:
        """ List shape generator summaries for an account

        :param str account_key: The unique key of the account
        :return: The matching shape generator summaries
        :rtype: list[ShapeGeneratorSummaryModel]
        """
        pass

    @abstractmethod
    def find_shape_generator(self, key: str) -> ShapeGeneratorDetailsModel:
        """ Find a shape generator by its unique key

        :param str key: The unique key of the shape generator
        :return: The shape generator's details
        :rtype: ShapeGeneratorDetailsModel
        """
        pass

    @abstractmethod
    def update_shape_generator(self, key: str, generator: ShapeGeneratorUpdateModel) -> ShapeGeneratorDetailsModel:
        """ Full-replace update of a generator's rules (name/params/boundary/label prefix). Does
        not itself change its cached generated geometry - see regenerate_shape_generator.

        :param str key: The unique key of the shape generator to update
        :param ShapeGeneratorUpdateModel generator: The replacement definition
        :return: The updated shape generator's details
        :rtype: ShapeGeneratorDetailsModel
        """
        pass

    @abstractmethod
    def regenerate_shape_generator(self, key: str) -> ShapeGeneratorDetailsModel:
        """ Re-run the generator's pipeline against its current rules and boundary shape, and
        persist the result as the new cached generated geometry.

        :param str key: The unique key of the shape generator to regenerate
        :return: The shape generator's details, with its refreshed cached output
        :rtype: ShapeGeneratorDetailsModel
        """
        pass

    @abstractmethod
    def commit_shape_generator(self, key: str) -> ShapeDetailsModel:
        """ Snapshot the generator's cached generated geometry into a brand-new, independent
        shape. The generator itself keeps running/re-tunable afterwards. Fails with a 400 if
        nothing has been generated yet (regenerate first).

        :param str key: The unique key of the shape generator to commit
        :return: The new shape created from the generator's output
        :rtype: ShapeDetailsModel
        """
        pass

    @abstractmethod
    def preview_shape_generator(self, key: str, seed_indices: list[int]) -> dict:
        """ Incrementally recompute only the cells around the given seed indices and return them
        as a GeoJSON FeatureCollection, without touching the generator's cached
        `generatedGeojson`. For instant feedback on a seed drag; voronoi generators only.

        :param str key: The unique key of the shape generator
        :param list[int] seed_indices: Indices of the seed points that moved
        :return: A GeoJSON FeatureCollection of the recomputed cells
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_nearby_tracks(self, account_key: str, track_filter: NearbyTracksFilterModel) -> list[NearbyTrackModel]:
        """ Find the account's Track activities whose recorded extent overlaps a bounding box -
        candidate input for idw/nn shape generators.

        :param str account_key: The unique key of the account
        :param NearbyTracksFilterModel track_filter: The query bounding box
        :return: The matching Track candidates
        :rtype: list[NearbyTrackModel]
        """
        pass

    @abstractmethod
    def delete_shape_generator(self, key: str) -> None:
        """ Delete a shape generator by its unique key

        :param str key: The unique key of the shape generator to delete
        """
        pass


class InMotionAudit(ABC):
    """ Write-only access to the external audit log: third-party integrations record their own
    audit trail entries here, distinct from inMotion's internal account/user audit trail. """

    @abstractmethod
    def create_audit_batch(self, batch: ExternalAuditBatchModel) -> list[ActivityBatchResultModel]:
        """ Write a batch of external audit records (max 100 per batch)

        :param ExternalAuditBatchModel batch: The records to write, optionally scoped to an account
        :return: One result per submitted record, in the same order, each carrying its own status
        :rtype: list[ActivityBatchResultModel]
        """
        pass


class InMotionMqttDeployment(ABC):
    """ MQTT ingestion deployments: a `type: mqtt` (schema-v2) Device Config is the *class*;
    registering a deployment against a published version of it is what creates the backing Site
    activity (sensor schema from the config's `variables:` block) and mints the scoped,
    publish-only API key the device authenticates to the broker with.

    Every method is admin-gated on the account. The scoped key value is returned exactly once, in
    the register / rotate-key response - it is not recoverable afterwards. Responses have no fixed
    schema, so each method returns a raw ``dict`` (or ``list[dict]``). """

    @abstractmethod
    def register_mqtt_deployment(self, account_key: str, registration: MqttDeploymentRegistrationModel) -> dict:
        """ Register a deployment against a published `type: mqtt` device-config. Creates a Site
        activity from the config's `variables:` block, mints a scoped publish-only key, and
        returns ``{deploymentId, apiKey, keyName, keyExpiryOn, topicPrefix, brokerHost,
        activityKey, deviceConfigName, deviceConfigVersion, deviceConfigSemanticVersion}``. The
        ``apiKey`` is shown only in this response.

        :param str account_key: The unique key of the account
        :param MqttDeploymentRegistrationModel registration: The deployment to register
        :return: The registered deployment, including its one-time publish key
        :rtype: dict
        """
        pass

    @abstractmethod
    def list_mqtt_deployments(self, account_key: str) -> dict:
        """ List the account's MQTT ingestion deployments as ``{"deployments": [...]}``. Each row
        carries ``activityExists`` - False (or None if it could not be checked) means the backing
        Site activity has been deleted and the deployment must be re-registered.

        :param str account_key: The unique key of the account
        :return: ``{"deployments": [...]}``
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_mqtt_deployment(self, account_key: str, deployment_id: str, update: MqttDeploymentUpdateModel) -> dict:
        """ Update mutable properties of a deployment (currently only ``name``). The backing Site
        activity is not renamed.

        :param str account_key: The unique key of the account
        :param str deployment_id: The deployment's id
        :param MqttDeploymentUpdateModel update: The fields to change
        :return: ``{deploymentId, name}``
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_mqtt_deployment(self, account_key: str, deployment_id: str) -> dict:
        """ Remove the deployment row and revoke its scoped publish key. The backing Site activity
        is left in place (archival is a separate action); the response reports
        ``{deploymentId, activityKey, activityRetained}``.

        :param str account_key: The unique key of the account
        :param str deployment_id: The deployment's id
        :return: ``{deploymentId, activityKey, activityRetained}``
        :rtype: dict
        """
        pass

    @abstractmethod
    def repoint_mqtt_deployment(self, account_key: str, deployment_id: str) -> dict:
        """ Move the deployment to the account's newest published version of the same
        device-config so the subscriber picks up its new decode/routing/scaling rules. The
        backing activity's variable set is fixed, so any variables a newer version adds come back
        in ``unmappedVariables``. Idempotent - returns ``changed=False`` when already current.

        :param str account_key: The unique key of the account
        :param str deployment_id: The deployment's id
        :return: The re-point outcome (``changed`` plus version details, and ``unmappedVariables``
            when it moved)
        :rtype: dict
        """
        pass

    @abstractmethod
    def rotate_mqtt_deployment_key(self, account_key: str, deployment_id: str) -> dict:
        """ Mint a fresh publish-only key and revoke the old one, for a lost or compromised
        credential. The ``deploymentId``, ``topicPrefix`` and backing activity are unchanged; the
        new key is returned once (``{deploymentId, apiKey, topicPrefix, brokerHost}``) and any
        live broker session on the old key is force-disconnected.

        :param str account_key: The unique key of the account
        :param str deployment_id: The deployment's id
        :return: ``{deploymentId, apiKey, topicPrefix, brokerHost}``
        :rtype: dict
        """
        pass


class InMotionModel(ABC):
    """ Model catalogue: the models (equipment/sensor taxonomies) visible to or activated by an
    account, their node trees, and the tagging of data streams against tree nodes.

    ``select_model``/``deselect_model``/``tag_stream``/``untag_stream`` return a raw ``dict``
    (e.g. ``{"selected": True}``) rather than a typed model, since the server returns an ad hoc
    acknowledgement object with no declared schema. """

    @abstractmethod
    def find_visible_models(self, account_key: str) -> list[ModelSummaryModel]:
        """ List the models visible to an account

        :param str account_key: The unique key of the account
        :return: Summaries of the visible models
        :rtype: list[ModelSummaryModel]
        """
        pass

    @abstractmethod
    def find_selected_models(self, account_key: str) -> list[ModelSummaryModel]:
        """ List the models an account has activated

        :param str account_key: The unique key of the account
        :return: Summaries of the activated models
        :rtype: list[ModelSummaryModel]
        """
        pass

    @abstractmethod
    def find_model_tree(self, key: str, account_key: str) -> ModelTreeModel:
        """ Find a model's node tree

        :param str key: The unique key of the model
        :param str account_key: The unique key of the account
        :return: The model's summary and its tree of nodes
        :rtype: ModelTreeModel
        """
        pass

    @abstractmethod
    def select_model(self, key: str, account_key: str) -> dict:
        """ Activate a model for an account

        :param str key: The unique key of the model
        :param str account_key: The unique key of the account
        :return: A raw dict acknowledging the selection, e.g. {"selected": True}
        :rtype: dict
        """
        pass

    @abstractmethod
    def deselect_model(self, key: str, account_key: str) -> dict:
        """ Deactivate a model for an account

        :param str key: The unique key of the model
        :param str account_key: The unique key of the account
        :return: A raw dict acknowledging the deselection, e.g. {"selected": False}
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_streams_for_node(self, key: str, account_key: str, path: Optional[str] = None) -> list[str]:
        """ Find the data stream keys tagged at a model tree node

        :param str key: The unique key of the model
        :param str account_key: The unique key of the account
        :param Optional[str] path: An optional path to a specific node within the tree
        :return: The matching data stream keys
        :rtype: list[str]
        """
        pass

    @abstractmethod
    def find_tags_for_stream(self, data_stream_key: str) -> list[StreamTagModel]:
        """ Find the model tree tags applied to a data stream

        :param str data_stream_key: The unique key of the data stream
        :return: The matching tags
        :rtype: list[StreamTagModel]
        """
        pass

    @abstractmethod
    def find_tags_for_account(self, account_key: str) -> list[StreamTagModel]:
        """ Find every model tree tag an account has made

        :param str account_key: The unique key of the account
        :return: The matching tags
        :rtype: list[StreamTagModel]
        """
        pass

    @abstractmethod
    def tag_stream(self, data_stream_key: str, account_key: str, tag: StreamTagRequestModel) -> dict:
        """ Tag a data stream against a model tree node

        :param str data_stream_key: The unique key of the data stream
        :param str account_key: The unique key of the account
        :param StreamTagRequestModel tag: The model and node path to tag against
        :return: A raw dict acknowledging the tag, e.g. {"tagged": True}
        :rtype: dict
        """
        pass

    @abstractmethod
    def untag_stream(self, data_stream_key: str, account_key: str, tag: StreamTagRequestModel) -> dict:
        """ Remove a tag from a data stream

        :param str data_stream_key: The unique key of the data stream
        :param str account_key: The unique key of the account
        :param StreamTagRequestModel tag: The model and node path to untag
        :return: A raw dict acknowledging the untag, e.g. {"tagged": False}
        :rtype: dict
        """
        pass


class InMotionDataStream(ABC):
    """ Data stream management: the data stream entity itself, its hyperslab (array/gridded) data
    channels, and its blob (byte-oriented) data channels.

    A handful of methods here return a raw ``dict`` rather than a typed model. This isn't a
    shortcut - those specific endpoints (hyperslab channel management, and hyperslab invariant/
    record data read and write) have no fixed JSON schema on the server: their shape is derived
    dynamically per data-channel definition (variable names/types), not declared as a dataclass
    anywhere in the server's own model layer. Modeling them as a fixed dataclass here would be
    guessing a schema the server itself doesn't have.
    """

    @abstractmethod
    def create_data_stream(self, creator: DataStreamCreatorModel) -> DataStreamDetailsModel:
        """ Create a new data stream

        :param DataStreamCreatorModel creator: The definition of the data stream to create
        :return: The created data stream's details
        :rtype: DataStreamDetailsModel
        """
        pass

    @abstractmethod
    def update_data_stream(self, key: str, creator: DataStreamCreatorModel) -> DataStreamDetailsModel:
        """ Update an existing data stream

        :param str key: The unique key of the data stream to update
        :param DataStreamCreatorModel creator: The updated definition of the data stream
        :return: The updated data stream's details
        :rtype: DataStreamDetailsModel
        """
        pass

    @abstractmethod
    def find_data_stream(self, key: str) -> DataStreamDetailsModel:
        """ Find a data stream by its unique key

        :param str key: The unique key of the data stream
        :return: The data stream's details
        :rtype: DataStreamDetailsModel
        """
        pass

    @abstractmethod
    def delete_data_stream(self, key: str) -> dict:
        """ Delete a data stream

        :param str key: The unique key of the data stream to delete
        :return: A raw dict with a 'message' key confirming deletion
        :rtype: dict
        """
        pass

    @abstractmethod
    def unlock_data_stream(self, key: str) -> dict:
        """ Unlock a data stream so that it can be modified or updated

        :param str key: The unique key of the data stream to unlock
        :return: A raw dict with a 'message' key confirming the unlock
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_data_streams(self, data_stream_filter: DataStreamFilterModel) -> list[DataStreamSummaryModel]:
        """ Find data streams matching a filter

        :param DataStreamFilterModel data_stream_filter: The filter to apply to the search
        :return: Summaries of the matching data streams
        :rtype: list[DataStreamSummaryModel]
        """
        pass

    @abstractmethod
    def find_data_streams_by_name(self, account: str, name_pattern: str) -> list[DataStreamSummaryModel]:
        """ Find data streams for an account matching a (partial) name

        :param str account: The unique key of the account
        :param str name_pattern: A partial name to match data streams against
        :return: Summaries of the matching data streams
        :rtype: list[DataStreamSummaryModel]
        """
        pass

    @abstractmethod
    def create_hyperslab_channel(self, key: str, creator: DataChannelCreatorModel) -> dict:
        """ Create a hyperslab (array/gridded) data channel on a data stream

        :param str key: The unique key of the data stream
        :param DataChannelCreatorModel creator: The definition of the data channel to create
        :return: A raw dict with 'dsKey', 'channelType', 'status', and 'dataChannel' keys
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_hyperslab_channel(self, key: str, channel_code: str, creator: DataChannelCreatorModel) -> dict:
        """ Update an existing hyperslab data channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type to update
        :param DataChannelCreatorModel creator: The updated definition of the data channel
        :return: A raw dict with 'dsKey', 'channelType', 'status', and 'dataChannel' keys
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_hyperslab_channel(self, key: str, channel_code: str) -> dict:
        """ Delete a hyperslab data channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type to delete
        :return: A raw dict with 'dsKey', 'channelType', and 'status' keys
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_invariant_hyperslab_data(self, key: str, channel_code: str) -> dict:
        """ Retrieve the invariant (static, non-time-varying) data for a hyperslab channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :return: A raw dict of the invariant data, shaped per the channel's own variable definitions
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_invariant_hyperslab_data(self, key: str, channel_code: str, data: dict) -> dict:
        """ Update the invariant (static, non-time-varying) data for a hyperslab channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param dict data: The invariant data, shaped per the channel's own variable definitions
        :return: A raw dict with a 'message' key confirming the update
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_hyperslab_record_data(self, key: str, channel_code: str, start: datetime, end: datetime) -> dict:
        """ Retrieve hyperslab record (time-varying) data within a time range

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param datetime start: The start of the time range (inclusive)
        :param datetime end: The end of the time range (inclusive)
        :return: A raw dict of the record data, shaped per the channel's own variable definitions
        :rtype: dict
        """
        pass

    @abstractmethod
    def retrieve_statistics(self, key: str, channel_code: str, start: datetime, end: datetime,
                            max_points: Optional[int] = None, bucket_ms: Optional[int] = None,
                            unit_system: Optional[str] = None) -> StatisticsModel:
        """ Retrieve roll-up statistics (per-bucket count, mean, spread) for a window of a channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code of the source channel (not a roll-up channel)
        :param datetime start: The start of the window (naive values are taken as UTC)
        :param datetime end: The end of the window
        :param int max_points: The most buckets to return; coarser buckets are chosen to fit
        :param int bucket_ms: A bucket length to ask for, instead of letting the server choose
        :param str unit_system: The unit system for the values (default: the user's preferred system)
        :return: The bucket times and per-variable columns (n, mean, min, max, ...); `available`
                 is false when no roll-up covers the request, in which case read the raw records instead
        :rtype: StatisticsModel
        """
        pass

    @abstractmethod
    def update_hyperslab_record_data(self, key: str, channel_code: str, data: dict) -> dict:
        """ Update hyperslab record (time-varying) data

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param dict data: The record data, shaped per the channel's own variable definitions
        :return: A raw dict with a 'message' key confirming the update
        :rtype: dict
        """
        pass

    @abstractmethod
    def create_blob_channel(self, key: str, creator: DataChannelCreatorModel) -> dict:
        """ Create a blob (byte-oriented) data channel on a data stream

        :param str key: The unique key of the data stream
        :param DataChannelCreatorModel creator: The definition of the data channel to create
        :return: A raw dict with 'dsKey', 'channelType', 'status', and 'dataChannel' keys
        :rtype: dict
        """
        pass

    @abstractmethod
    def update_blob_channel(self, key: str, channel_code: str, creator: DataChannelCreatorModel) -> dict:
        """ Update an existing blob data channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type to update
        :param DataChannelCreatorModel creator: The updated definition of the data channel
        :return: A raw dict with 'dsKey', 'channelType', 'status', and 'dataChannel' keys
        :rtype: dict
        """
        pass

    @abstractmethod
    def delete_blob_channel(self, key: str, channel_code: str) -> dict:
        """ Delete a blob data channel

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type to delete
        :return: A raw dict with 'dsKey', 'channelType', and 'status' keys
        :rtype: dict
        """
        pass

    @abstractmethod
    def find_invariant_blob_data(self, key: str, channel_code: str, profile: str) -> DataStreamInvariantBlobMetadataModel:
        """ Retrieve the metadata for the invariant (static) blob data of a channel/profile

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param str profile: The storage profile to retrieve
        :return: The invariant blob's metadata
        :rtype: DataStreamInvariantBlobMetadataModel
        """
        pass

    @abstractmethod
    def update_invariant_blob_data(self, key: str, channel_code: str, profile: str, data: bytes) -> DataStreamInvariantBlobMetadataModel:
        """ Update the invariant (static) blob data of a channel/profile

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param str profile: The storage profile to update
        :param bytes data: The raw bytes to store
        :return: The updated invariant blob's metadata
        :rtype: DataStreamInvariantBlobMetadataModel
        """
        pass

    @abstractmethod
    def register_invariant_blob_data(self, key: str, channel_code: str, profile: str, data_uuid: str) -> DataStreamInvariantBlobMetadataModel:
        """ Register already-uploaded data as the invariant (static) blob of a channel/profile

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param str profile: The storage profile to update
        :param str data_uuid: The identifier of the stored data to register
        :return: The registered invariant blob's metadata
        :rtype: DataStreamInvariantBlobMetadataModel
        """
        pass

    @abstractmethod
    def find_blob_record_data(self, key: str, channel_code: str, start: datetime, end: datetime, profile: str) -> dict[str, DataStreamRecordsBlobMetadataModel]:
        """ Retrieve the metadata for blob record data within a time range

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param datetime start: The start of the time range (inclusive)
        :param datetime end: The end of the time range (inclusive)
        :param str profile: The storage profile to retrieve
        :return: A map of interval identifier to the matching blob record's metadata
        :rtype: dict[str, DataStreamRecordsBlobMetadataModel]
        """
        pass

    @abstractmethod
    def find_latest_blob_record_data(self, key: str, channel_code: str, profile: str) -> DataStreamRecordsBlobMetadataModel:
        """ Retrieve the metadata for the most recent blob record data of a channel/profile

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param str profile: The storage profile to retrieve
        :return: The latest blob record's metadata
        :rtype: DataStreamRecordsBlobMetadataModel
        """
        pass

    @abstractmethod
    def update_blob_record_data(self, key: str, channel_code: str, start: datetime, end: datetime, profile: str, data: bytes) -> DataStreamRecordsBlobMetadataModel:
        """ Update blob record data within a time range

        :param str key: The unique key of the data stream
        :param str channel_code: The code identifying the channel type
        :param datetime start: The start of the time range (inclusive)
        :param datetime end: The end of the time range (inclusive)
        :param str profile: The storage profile to update
        :param bytes data: The raw bytes to store
        :return: The updated blob record's metadata
        :rtype: DataStreamRecordsBlobMetadataModel
        """
        pass

    @abstractmethod
    def open_blob_stream(self, key: str, blob_key: str) -> bytes:
        """ Open and read a raw blob's byte stream

        :param str key: The unique key of the data stream
        :param str blob_key: The unique key of the blob to read
        :return: The raw blob content
        :rtype: bytes
        """
        pass

    @abstractmethod
    def find_blobs(self, data_stream_filter: DataStreamFilterModel) -> list[DataStreamBlobSummaryModel]:
        """ Find data stream blobs matching a filter

        :param DataStreamFilterModel data_stream_filter: The filter to apply to the search
        :return: Summaries of the matching data stream blobs
        :rtype: list[DataStreamBlobSummaryModel]
        """
        pass


class InMotionNotebook(ABC):
    """ The notebook: an account's Events and Activities as one chronological list, and the notebooks (Folios) a user keeps.
    """

    @abstractmethod
    def find_entries(self, request: NotebookFilterModel) -> list[NotebookEntryModel]:
        """ The events and activities of accounts in time order, newest first, limited by kind, owner, time, text, category or area.

        :param NotebookFilterModel request: Which entries to list
        :return: The entries
        """
        pass

    @abstractmethod
    def find_counts(self, request: NotebookCountsModel) -> list[NotebookBucketModel]:
        """ How many entries fall in each year, quarter, month or day, with empty periods included, for drawing a time bar.

        :param NotebookCountsModel request: Which entries to count and the period
        :return: The periods, oldest first
        """
        pass

    @abstractmethod
    def find_default_notebook(self, account_key: str) -> FolioDetailsModel:
        """ The caller's default notebook in an account, made on first use.

        :param str account_key: The account
        :return: The notebook
        """
        pass

    @abstractmethod
    def find_notebooks(self, account_key: str) -> list[FolioSummaryModel]:
        """ The caller's notebooks in an account, oldest first; the oldest is the default.

        :param str account_key: The account
        :return: The notebooks
        """
        pass

    @abstractmethod
    def create_notebook(self, account_key: str, notebook: NotebookCreateModel) -> FolioDetailsModel:
        """ Make another notebook for the caller.

        :param str account_key: The account
        :param NotebookCreateModel notebook: The name and description
        :return: The notebook
        """
        pass

    @abstractmethod
    def find_notebooks_holding(self, account_key: str, event_key: str) -> list[FolioSummaryModel]:
        """ The caller's notebooks that hold an Event.

        :param str account_key: The account
        :param str event_key: The Event
        :return: The notebooks
        """
        pass

    @abstractmethod
    def find_notebook_entries(self, key: str, request: NotebookInFilterModel) -> list[NotebookEntryModel]:
        """ The entries of one notebook, newest first.

        :param str key: The notebook
        :param NotebookInFilterModel request: Which entries to list
        :return: The entries
        """
        pass

    @abstractmethod
    def find_notebook_counts(self, key: str, request: NotebookInCountsModel) -> list[NotebookBucketModel]:
        """ How many entries of one notebook fall in each period.

        :param str key: The notebook
        :param NotebookInCountsModel request: Which entries to count and the period
        :return: The periods
        """
        pass

    @abstractmethod
    def add_to_notebook(self, key: str, request: NotebookAddModel) -> dict:
        """ Put an existing Event in a notebook.

        :param str key: The notebook
        :param NotebookAddModel request: The Event, and whether it goes when the notebook goes
        :return: An empty object
        """
        pass

    @abstractmethod
    def set_notebook_note(self, key: str, request: NotebookNoteModel) -> dict:
        """ Set the note on a notebook entry.

        :param str key: The notebook
        :param NotebookNoteModel request: The entry and its note
        :return: An empty object
        """
        pass

    @abstractmethod
    def rename_notebook(self, key: str, request: NotebookRenameModel) -> FolioDetailsModel:
        """ Rename a notebook.

        :param str key: The notebook
        :param NotebookRenameModel request: The name and description
        :return: The notebook
        """
        pass


class InMotionForms(ABC):
    """ The forms an account fills in as Events, and the submissions made to them.
    """

    @abstractmethod
    def find_forms(self, account_key: str) -> list[FormSummaryModel]:
        """ The forms an account may use.

        :param str account_key: The account
        :return: The forms
        """
        pass

    @abstractmethod
    def create_form(self, account_key: str, form: FormDetailsModel) -> FormDetailsModel:
        """ Make a form for an account.

        :param str account_key: The account
        :param FormDetailsModel form: The form
        :return: The form as stored
        """
        pass

    @abstractmethod
    def find_selected_forms(self, account_key: str) -> list[FormSummaryModel]:
        """ The forms an account has selected.

        :param str account_key: The account
        :return: The forms
        """
        pass

    @abstractmethod
    def find_form(self, key: str, account_key: str) -> FormDetailsModel:
        """ Find a form.

        :param str key: The form
        :param str account_key: The account
        :return: The form
        """
        pass

    @abstractmethod
    def select_form(self, key: str, account_key: str) -> dict:
        """ Select a form for an account.

        :param str key: The form
        :param str account_key: The account
        :return: An empty object
        """
        pass

    @abstractmethod
    def deselect_form(self, key: str, account_key: str) -> dict:
        """ Deselect a form for an account.

        :param str key: The form
        :param str account_key: The account
        :return: An empty object
        """
        pass

    @abstractmethod
    def withdraw_form(self, key: str, account_key: str) -> dict:
        """ Withdraw a form so it is no longer offered.

        :param str key: The form
        :param str account_key: The account
        :return: An empty object
        """
        pass

    @abstractmethod
    def find_form_submissions(self, key: str, account_key: str) -> list[EventFormSummaryModel]:
        """ The submissions of a form.

        :param str key: The form
        :param str account_key: The account
        :return: The submissions
        """
        pass


class InMotionAssets(ABC):
    """ The asset register of an account: the plant and equipment whose data it holds, their types and the Sites or streams they are tied to.
    """

    @abstractmethod
    def find_asset_types(self, account_key: str) -> list[AssetTypeModel]:
        """ The asset types of an account.

        :param str account_key: The account
        :return: The asset types
        """
        pass

    @abstractmethod
    def save_asset_type(self, account_key: str, asset_type: dict[str, Any]) -> AssetTypeModel:
        """ Add an asset type, or replace the name and attributes of the one with the key in the body. Needs account admin.

        :param str account_key: The account
        :param dict asset_type: The asset type: key, name, attributes and data
        :return: The asset type as stored
        """
        pass

    @abstractmethod
    def delete_asset_type(self, key: str, account_key: str) -> dict:
        """ Delete an asset type. Needs account admin.

        :param str key: The asset type
        :param str account_key: The account
        :return: An empty object
        """
        pass

    @abstractmethod
    def find_assets(self, account_key: str, type_key: Optional[str] = None) -> list[AssetModel]:
        """ The assets of an account, optionally of one type.

        :param str account_key: The account
        :param Optional[str] type_key: Keep assets of this type
        :return: The assets
        """
        pass

    @abstractmethod
    def create_asset(self, account_key: str, asset: AssetRequestModel) -> AssetModel:
        """ Create an asset. Needs account admin.

        :param str account_key: The account
        :param AssetRequestModel asset: The type, name and attributes
        :return: The asset
        """
        pass

    @abstractmethod
    def find_asset(self, key: str, account_key: str) -> AssetModel:
        """ Find an asset.

        :param str key: The asset
        :param str account_key: The account
        :return: The asset
        """
        pass

    @abstractmethod
    def update_asset(self, key: str, account_key: str, asset: AssetRequestModel) -> AssetModel:
        """ Change an asset. Needs account admin.

        :param str key: The asset
        :param str account_key: The account
        :param AssetRequestModel asset: The new name and attributes
        :return: The asset
        """
        pass

    @abstractmethod
    def delete_asset(self, key: str, account_key: str) -> dict:
        """ Delete an asset. Needs account admin.

        :param str key: The asset
        :param str account_key: The account
        :return: An empty object
        """
        pass

    @abstractmethod
    def find_asset_tags(self, key: str, account_key: str) -> list[AssetTagModel]:
        """ The Sites and streams an asset is tied to, with the times.

        :param str key: The asset
        :param str account_key: The account
        :return: The tags
        """
        pass

    @abstractmethod
    def add_asset_tag(self, key: str, account_key: str, tag: AssetTagRequestModel) -> AssetTagModel:
        """ Tie an asset to a Site or stream for a period. Needs account admin.

        :param str key: The asset
        :param str account_key: The account
        :param AssetTagRequestModel tag: What it is tied to and when
        :return: The tag
        """
        pass

    @abstractmethod
    def delete_asset_tag(self, key: str, tag_id: int, account_key: str) -> dict:
        """ Remove a tag of an asset. Needs account admin.

        :param str key: The asset
        :param int tag_id: The tag
        :param str account_key: The account
        :return: An empty object
        """
        pass

    @abstractmethod
    def find_assets_at(self, account_key: str, target_kind: str, target_key: str, time_from: str, time_to: str) -> list[AssetAtModel]:
        """ The assets that produced a Site's or stream's data in a period.

        :param str account_key: The account
        :param str target_kind: `site` or `stream`
        :param str target_key: The Site or stream
        :param str time_from: Start, an ISO 8601 time
        :param str time_to: End, an ISO 8601 time
        :return: The assets with the tag that matched
        """
        pass

    @abstractmethod
    def find_asset_data(self, account_key: str, sdt: str, asset_key: Optional[str] = None, time_from: Optional[str] = None, time_to: Optional[str] = None) -> list[AssetDataModel]:
        """ Where the data of a Standard Data Type lives for assets.

        :param str account_key: The account
        :param str sdt: The Standard Data Type
        :param Optional[str] asset_key: Keep one asset
        :param Optional[str] time_from: Start, an ISO 8601 time
        :param Optional[str] time_to: End, an ISO 8601 time
        :return: Where each asset's data is
        """
        pass

    @abstractmethod
    def export_assets(self, account_key: str) -> str:
        """ The asset types, assets and ties of an account as YAML.

        :param str account_key: The account
        :return: The YAML text
        """
        pass

    @abstractmethod
    def load_assets(self, account_key: str, yaml_text: str) -> AssetLoadModel:
        """ Load the asset types, assets and ties a YAML document describes. Needs account admin.

        :param str account_key: The account
        :param str yaml_text: The YAML document
        :return: What was added and changed
        """
        pass


class InMotionIngest(ABC):
    """ Checks on ingestion jobs and mappings, made without storing anything.
    """

    @abstractmethod
    def validate_job(self, yaml_text: str) -> IngestValidationModel:
        """ Check the text of an ingestion job by its structure alone, without opening any file or storing anything.

        :param str yaml_text: The job
        :return: Whether it is sound, and each problem with its path
        """
        pass

    @abstractmethod
    def validate_mapping(self, yaml_text: str, account_key: Optional[str] = None) -> IngestValidationModel:
        """ Check the text of an ingestion mapping by its structure alone. Given an account, the check also knows the account's own Standard Data Types.

        :param str yaml_text: The mapping
        :param Optional[str] account_key: The account whose types the mapping may use
        :return: Whether it is sound, and each problem with its path
        """
        pass


class InMotionSession(ABC):
    @abstractmethod
    def disconnect(self) -> None:
        """ Disconnect the session """
        pass

    @abstractmethod
    def activities(self) -> InMotionActivities:
        """ Retrieve the activities interface for the session

        :return: The activities interface
        :rtype: InMotionActivities
        """
        pass

    @abstractmethod
    def accounts(self) -> InMotionAccounts:
        """ Retrieve the account management interface for the session

        :return: The account management interface
        :rtype: InMotionAccounts
        """
        pass

    @abstractmethod
    def events(self) -> InMotionEvents:
        """ Retrieve the event management interface for the session

        :return: The event management interface
        :rtype: InMotionEvents
        """
        pass

    @abstractmethod
    def dev_keys(self) -> InMotionDevKeys:
        """ Retrieve the developer key management interface for the session

        :return: The developer key management interface
        :rtype: InMotionDevKeys
        """
        pass

    @abstractmethod
    def api_keys(self) -> InMotionApiKeys:
        """ Retrieve the API key management interface for the session

        :return: The API key management interface
        :rtype: InMotionApiKeys
        """
        pass

    @abstractmethod
    def user(self) -> InMotionUser:
        """ Retrieve the user management interface for the session

        :return: The user management interface
        :rtype: InMotionUser
        """
        pass

    @abstractmethod
    def activity_config(self) -> InMotionActivityConfig:
        """ Retrieve the activity configuration interface for the session

        :return: The activity configuration interface
        :rtype: InMotionActivityConfig
        """
        pass

    @abstractmethod
    def upload(self) -> InMotionUpload:
        """ Retrieve the upload management interface for the session

        :return: The upload management interface
        :rtype: InMotionUpload
        """
        pass

    @abstractmethod
    def folio(self) -> InMotionFolio:
        """ Retrieve the folio management interface for the session

        :return: The folio management interface
        :rtype: InMotionFolio
        """
        pass

    @abstractmethod
    def data_stream(self) -> InMotionDataStream:
        """ Retrieve the data stream management interface for the session

        :return: The data stream management interface
        :rtype: InMotionDataStream
        """
        pass

    @abstractmethod
    def shape(self) -> InMotionShape:
        """ Retrieve the shape management interface for the session

        :return: The shape management interface
        :rtype: InMotionShape
        """
        pass

    @abstractmethod
    def datasets(self) -> InMotionDatasets:
        """ Retrieve the gridded dataset interface for the session

        :return: The dataset interface
        :rtype: InMotionDatasets
        """
        pass

    @abstractmethod
    def explorer(self) -> InMotionExplorer:
        """ Retrieve the Explorer catalog interface for the session

        :return: The Explorer catalog interface
        :rtype: InMotionExplorer
        """
        pass

    @abstractmethod
    def shape_generator(self) -> InMotionShapeGenerator:
        """ Retrieve the shape generator management interface for the session

        :return: The shape generator management interface
        :rtype: InMotionShapeGenerator
        """
        pass

    @abstractmethod
    def audit(self) -> InMotionAudit:
        """ Retrieve the external audit interface for the session

        :return: The external audit interface
        :rtype: InMotionAudit
        """
        pass

    @abstractmethod
    def model(self) -> InMotionModel:
        """ Retrieve the model catalogue interface for the session

        :return: The model catalogue interface
        :rtype: InMotionModel
        """
        pass

    @abstractmethod
    def mqtt_deployment(self) -> InMotionMqttDeployment:
        """ Retrieve the MQTT ingestion deployment interface for the session

        :return: The MQTT ingestion deployment interface
        :rtype: InMotionMqttDeployment
        """
        pass

    @abstractmethod
    def notebook(self) -> InMotionNotebook:
        """ Retrieve the notebook interface for the session

        :return: The notebook interface
        :rtype: InMotionNotebook
        """
        pass

    @abstractmethod
    def forms(self) -> InMotionForms:
        """ Retrieve the forms interface for the session

        :return: The forms interface
        :rtype: InMotionForms
        """
        pass

    @abstractmethod
    def assets(self) -> InMotionAssets:
        """ Retrieve the asset register interface for the session

        :return: The asset register interface
        :rtype: InMotionAssets
        """
        pass

    @abstractmethod
    def ingest(self) -> InMotionIngest:
        """ Retrieve the ingestion check interface for the session

        :return: The ingestion check interface
        :rtype: InMotionIngest
        """
        pass

    @property
    @abstractmethod
    def is_connected(self) -> bool:
        """ Determine if the session is connected

        :return: True if the session is connected, False otherwise
        :rtype: bool
        """
        pass

    @property
    @abstractmethod
    def base_url(self) -> str:
        """ The base URL for the inMotion instance

        :return: The base URL
        :rtype: str
        """
        pass

    @property
    @abstractmethod
    def api_path(self) -> str:
        """ The API path for the inMotion instance

        :return: The API path
        :rtype: str
        """
        pass

    @property
    @abstractmethod
    def account(self) -> str:
        """ The account associated with the session

        :return: The account
        :rtype: str
        """
        pass

    @abstractmethod
    def build_headers(self, content: str) -> dict[str, str]:
        """ Build the headers for a request to inMotion

        :param str content: The content to be sent in the request
        :return: The headers for the request
        :rtype: dict[str, str]
        """
        pass
