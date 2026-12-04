from datetime import datetime, timezone
from unittest.mock import MagicMock, patch

from inmotion.activities import InMotionActivitiesImpl
from inmotion.models import RegionSearchFilterModel, RegionSearchResultModel, ActivitySearchFilterModel, ActivityAnalyticsRequestModel, ActivityBatchCommandsModel, ActivityUpdateResponseModel, CoordinateConvention


def _fake_session():
    session = MagicMock()
    session.base_url = "http://example.test"
    session.api_path = "/api/v2"
    session.account = "my-account"
    session.build_headers.return_value = {"im-hmac": "sig"}
    return session


def test_publish_track_records_posts_to_correct_url_and_returns_parsed_model():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    mock_response = MagicMock(status_code=200)
    mock_response.json.return_value = {"key": "track-key-123"}

    with patch("inmotion.utils._http_session.request", return_value=mock_response) as mock_request:
        result = impl.publish_track_records("track-key-123", {"time": [1, 2], "value": [1.0, 2.0]})

    assert isinstance(result, ActivityUpdateResponseModel)
    assert result.key == "track-key-123"

    assert mock_request.call_args.args[0] == "POST"
    called_url = mock_request.call_args.args[1]
    assert called_url == "http://example.test/api/v2/activity/track/records/track-key-123"
    assert mock_request.call_args.kwargs["data"] == '{"time":[1,2],"value":[1.0,2.0]}'


def test_publish_site_records_uses_site_prefix_path():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    mock_response = MagicMock(status_code=200)
    mock_response.json.return_value = {"key": "site-key-456"}

    with patch("inmotion.utils._http_session.request", return_value=mock_response) as mock_request:
        impl.publish_site_records("site-key-456", {"time": [1], "value": [3.3]})

    assert mock_request.call_args.args[0] == "POST"
    called_url = mock_request.call_args.args[1]
    assert called_url == "http://example.test/api/v2/activity/site/records/site-key-456"


def test_find_track_activity_issues_a_get_and_delegates_to_request_json():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_track_activity("trk1")

    session.build_headers.assert_called_with(content='')
    assert mock_request_json.call_args.args[0] == "GET"
    called_url = mock_request_json.call_args.args[1]
    assert called_url == "http://example.test/api/v2/activity/track/trk1"


def test_find_site_activity_issues_a_get():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_site_activity("site1")

    assert mock_request_json.call_args.args[0] == "GET"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/site/site1"


def test_get_track_records_issues_a_get():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.get_track_records("trk1", None, None)

    assert mock_request_json.call_args.args[0] == "GET"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/records/trk1/0/0"


def test_get_site_records_issues_a_get():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.get_site_records("site1", None, None)

    assert mock_request_json.call_args.args[0] == "GET"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/site/records/site1/0/0"


def test_find_activities_within_time_range_issues_a_get():
    from datetime import datetime, timezone
    from inmotion.models import ActivitySearchFilterModel

    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_activities_within_time_range(ActivitySearchFilterModel(), datetime(2024, 1, 1, tzinfo=timezone.utc), datetime(2024, 1, 2, tzinfo=timezone.utc))

    assert mock_request_json.call_args.args[0] == "GET"


def test_find_latest_activity_stats_issues_a_get():
    from datetime import datetime, timezone

    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_latest_activity_stats(datetime(2024, 1, 1, tzinfo=timezone.utc))

    assert mock_request_json.call_args.args[0] == "GET"


def test_delete_track_activity_issues_a_delete():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    # The server answers a delete with no body, so it is not read as JSON.
    with patch("inmotion.activities.request_raw", return_value=b"") as mock_request_raw:
        impl.delete_track_activity("trk1")

    assert mock_request_raw.call_args.args[0] == "DELETE"
    assert mock_request_raw.call_args.args[1] == "http://example.test/api/v2/activity/track/trk1"


def test_unlock_track_activity_issues_a_put():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=None) as mock_request_json:
        impl.unlock_track_activity("trk1")

    assert mock_request_json.call_args.args[0] == "PUT"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/unlock/trk1"


def test_finish_track_activity_issues_a_put():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_raw", return_value=b"") as mock_request_raw:
        impl.finish_track_activity("trk1")

    assert mock_request_raw.call_args.args[0] == "PUT"
    assert mock_request_raw.call_args.args[1] == "http://example.test/api/v2/activity/track/finish/trk1"


def test_share_and_unshare_track_activity():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=None) as mock_request_json:
        impl.share_track_activity("trk1", "any")
    assert mock_request_json.call_args.args[0] == "POST"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/share/trk1/any"

    with patch("inmotion.activities.request_json", return_value=None) as mock_request_json:
        impl.unshare_track_activity("trk1", "any")
    assert mock_request_json.call_args.args[0] == "PUT"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/unshare/trk1/any"


def test_find_shared_track_activity_and_records_issue_gets():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_shared_track_activity("trk1")
    assert mock_request_json.call_args.args[0] == "GET"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/shared/trk1"

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_all_shared_track_records("trk1")
    assert mock_request_json.call_args.args[0] == "GET"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/shared/records/trk1"


def test_download_track_records_uses_request_raw():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_raw", return_value=b"csv,data") as mock_request_raw:
        result = impl.download_track_records("trk1", "csv")

    assert result == b"csv,data"
    assert mock_request_raw.call_args.args[0] == "GET"
    assert mock_request_raw.call_args.args[1] == "http://example.test/api/v2/activity/track/download/trk1/csv"


def test_find_shared_site_records_issues_a_get_with_time_range():
    from datetime import datetime, timezone

    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_shared_site_records("site1", datetime(2024, 1, 1, tzinfo=timezone.utc), datetime(2024, 1, 2, tzinfo=timezone.utc))

    assert mock_request_json.call_args.args[0] == "GET"
    called_url = mock_request_json.call_args.args[1]
    assert called_url.startswith("http://example.test/api/v2/activity/site/shared/records/site1/")


def test_find_latest_activity_stats_by_type_includes_cc_segment():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_latest_activity_stats_by_type(datetime(2024, 1, 1, tzinfo=timezone.utc), CoordinateConvention.TRACK)

    assert mock_request_json.call_args.args[0] == "GET"
    called_url = mock_request_json.call_args.args[1]
    assert called_url.startswith("http://example.test/api/v2/activities/latest/my-account/")
    assert called_url.endswith(f"/{CoordinateConvention.TRACK}")


def test_find_activity_master_data_issues_a_get():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_activity_master_data()

    assert mock_request_json.call_args.args[0] == "GET"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/master-data"


def test_find_activity_analytics_posts_the_request_body():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_activity_analytics(ActivityAnalyticsRequestModel(accounts=["acct1"]))

    assert mock_request_json.call_args.args[0] == "POST"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activities/analytics"
    assert '"acct1"' in mock_request_json.call_args.args[3]


def test_find_activity_track_metrics_uses_track_metrics_path():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_activity_track_metrics(ActivityAnalyticsRequestModel())

    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activities/analytics/track-metrics"


def test_find_activity_variable_stats_uses_variable_stats_path():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_activity_variable_stats(ActivityAnalyticsRequestModel())

    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activities/analytics/variable-stats"


def test_batch_record_update_posts_commands_and_uses_many_true():
    session = _fake_session()
    impl = InMotionActivitiesImpl(session)

    with patch("inmotion.activities.request_json", return_value=[]) as mock_request_json:
        impl.batch_record_update(ActivityBatchCommandsModel())

    assert mock_request_json.call_args.args[0] == "POST"
    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activities/batch"
    assert mock_request_json.call_args.kwargs["many"] is True


def test_find_latest_activity_stats_lite_adds_detail_query():
    impl = InMotionActivitiesImpl(_fake_session())

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_latest_activity_stats(datetime(2024, 1, 1, tzinfo=timezone.utc), lite=True)

    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activities/latest/my-account/1704067200000?detail=lite"


def test_find_all_track_records_after_adds_after_query():
    impl = InMotionActivitiesImpl(_fake_session())

    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        impl.find_all_track_records("trk1", after=datetime(2024, 1, 1, tzinfo=timezone.utc))

    assert mock_request_json.call_args.args[1] == "http://example.test/api/v2/activity/track/records/trk1?after=1704067200000"


def _requested_url(call):
    impl = InMotionActivitiesImpl(_fake_session())
    with patch("inmotion.activities.request_json", return_value=MagicMock()) as mock_request_json:
        call(impl)
    return mock_request_json.call_args.args[1]


def test_record_reads_can_ask_for_the_stored_units():
    base = "http://example.test/api/v2/activity"
    after = datetime(2024, 1, 1, tzinfo=timezone.utc)

    assert _requested_url(lambda a: a.find_all_track_records("t", units="base")) == f"{base}/track/records/t?units=base"
    assert _requested_url(lambda a: a.find_all_track_records("t", after=after, units="base")) == f"{base}/track/records/t?after=1704067200000&units=base"
    assert _requested_url(lambda a: a.get_track_records("t", after, after, units="base")) == f"{base}/track/records/t/1704067200000/1704067200000?units=base"
    assert _requested_url(lambda a: a.find_all_site_records("s", units="base")) == f"{base}/site/records/s?units=base"
    assert _requested_url(lambda a: a.get_site_records("s", after, after, units="base")) == f"{base}/site/records/s/1704067200000/1704067200000?units=base"


def test_record_reads_ask_for_no_units_by_default():
    base = "http://example.test/api/v2/activity"

    assert _requested_url(lambda a: a.find_all_track_records("t")) == f"{base}/track/records/t"
    assert _requested_url(lambda a: a.get_site_records("s", None, None)) == f"{base}/site/records/s/0/0"


def test_find_activities_loads_a_summary_carrying_retention_locked():
    impl = InMotionActivitiesImpl(_fake_session())

    mock_response = MagicMock(status_code=200)
    mock_response.json.return_value = {"activities": [{"activity": {
        "key": "k", "account": "a", "actType": "t", "name": "n", "comment": "", "tags": [],
        "sourceIdentifier": "s", "sourceCategory": "c", "sourceName": "sn", "acqConv": "SITE",
        "created": 1, "timezone": "UTC", "start": None, "end": None, "retentionLocked": True,
    }}]}
    with patch("inmotion.utils._http_session.request", return_value=mock_response):
        result = impl.find_activities(ActivitySearchFilterModel())

    assert result.activities[0].activity.retentionLocked is True


def test_search_tracks_by_region_posts_the_box_and_reads_the_hits():
    impl = InMotionActivitiesImpl(_fake_session())
    mock_response = MagicMock(status_code=200)
    mock_response.json.return_value = {
        "hits": [{"key": "t1", "name": "Run", "start": 1000, "end": 5000, "refined": True, "intervals": [{"start": 1000, "end": 2000}]}],
        "truncated": False,
    }

    with patch("inmotion.utils._http_session.request", return_value=mock_response) as mock_request:
        result = impl.search_tracks_by_region(RegionSearchFilterModel(south=-34.0, north=-33.0, west=150.0, east=151.0, from_=1000))

    assert isinstance(result, RegionSearchResultModel)
    assert result.hits[0].key == "t1" and result.hits[0].intervals[0].end == 2000 and not result.truncated
    assert mock_request.call_args.args[0] == "POST"
    assert mock_request.call_args.args[1] == "http://example.test/api/v2/activities/my-account/search/region"
    body = mock_request.call_args.kwargs["data"]
    assert '"from":1000' in body and '"from_"' not in body and '"south":-34.0' in body


_VARIABLE_STATS = {"nObs": 3, "minimum": 1.0, "p20": 1.1, "p50": 2.0, "avg": 2.0, "p80": 2.9, "maximum": 3.0}
_BLOCK = {"nRecords": 3, "startTime": 1000, "finishTime": 5000, "duration": 4000, "displacement": 1.5, "distance": 2.5,
          "ascent": 1.0, "descent": 0.5, "statistics": {"altitude": _VARIABLE_STATS}}


def test_track_records_load_the_markers_and_interval_statistics_as_the_server_sends_them():
    from inmotion.models import TrackRecordsModel
    from inmotion.utils import response_schema

    body = {
        "records": {"timeUtc": [1000, 2000, 5000]},
        "metadata": {},
        "markers": [{"distance": 1, "time": 2000, "latitude": -31.9, "longitude": 116.0, "altitude": 84.5}],
        "statistics": {
            "totals": _BLOCK,
            "intervals": {
                "byTime": [{**_BLOCK, "intervalStart": 1000, "intervalFinish": 3000}],
                "byDistance": [{**_BLOCK, "intervalStart": 0.0, "intervalFinish": 1.0}],
            },
        },
    }

    records = response_schema(TrackRecordsModel)().load(body)

    assert records.markers[0].time == 2000
    assert records.statistics.intervals.byTime[0].intervalFinish == 3000
    assert records.statistics.intervals.byTime[0].statistics["altitude"].nObs == 3
    assert records.statistics.intervals.byDistance[0].distance == 2.5
