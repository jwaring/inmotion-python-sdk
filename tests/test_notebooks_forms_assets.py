from unittest.mock import MagicMock, patch

import pytest

from inmotion.apikey_client import InMotionAPIKeySession
from inmotion.asset import InMotionAssetsImpl
from inmotion.credentials_client import InMotionCredentialsSession
from inmotion.datasets import InMotionDatasetsImpl
from inmotion.event import InMotionEventsImpl
from inmotion.form import InMotionFormsImpl
from inmotion.ingest import InMotionIngestImpl
from inmotion.models import (
    AssetRequestModel,
    AssetTagRequestModel,
    DatasetPlaceModel,
    DatasetPlaceRequestModel,
    EventBoxModel,
    EventEntryFilterModel,
    EventFormAnswersModel,
    NotebookAddModel,
    NotebookCountsModel,
    NotebookCreateModel,
    NotebookFilterModel,
)
from inmotion.notebook import InMotionNotebookImpl
from inmotion.user import InMotionUserImpl


def _session():
    session = MagicMock()
    session.base_url = "http://example.test"
    session.api_path = "/api/v2"
    session.account = "acct"
    session.build_headers.return_value = {"im-hmac": "sig"}
    return session


def _sent(module, name, call):
    """ Run `call` with the module's request function replaced and return (method, url, body, headers). """
    with patch(f"inmotion.{module}.{name}", return_value=MagicMock()) as sent:
        call()
    args = sent.call_args.args
    return args[0], args[1], args[3], args[2]


def test_the_sessions_implement_every_abstract_method():
    assert not InMotionAPIKeySession.__abstractmethods__
    assert not InMotionCredentialsSession.__abstractmethods__


def test_notebook_entries_are_listed_by_post():
    impl = InMotionNotebookImpl(_session())
    method, url, body, _ = _sent("notebook", "request_json",
                                 lambda: impl.find_entries(NotebookFilterModel(accounts=["a"], mine=True,
                                                                              box=EventBoxModel(-31.0, -32.0, 115.0, 116.0))))
    assert (method, url) == ("POST", "http://example.test/api/v2/notebook/entries")
    assert '"accounts":["a"]' in body and '"mine":true' in body and '"minLatitude":-31.0' in body


def test_notebook_counts_by_period():
    impl = InMotionNotebookImpl(_session())
    method, url, body, _ = _sent("notebook", "request_json",
                                 lambda: impl.find_counts(NotebookCountsModel(accounts=["a"], unit="month")))
    assert (method, url) == ("POST", "http://example.test/api/v2/notebook/counts")
    assert '"unit":"month"' in body


@pytest.mark.parametrize("call, expected", [
    (lambda i: i.find_default_notebook("a b"), ("GET", "/notebook/default/a%20b")),
    (lambda i: i.find_notebooks("acct"), ("GET", "/notebook/list/acct")),
    (lambda i: i.create_notebook("acct", NotebookCreateModel(name="Field")), ("POST", "/notebook/create/acct")),
    (lambda i: i.find_notebooks_holding("acct", "ev1"), ("GET", "/notebook/holding/acct/ev1")),
    (lambda i: i.add_to_notebook("nb", NotebookAddModel(eventKey="ev1")), ("POST", "/notebook/nb/add")),
])
def test_notebook_calls(call, expected):
    impl = InMotionNotebookImpl(_session())
    method, url, _, _ = _sent("notebook", "request_json", lambda: call(impl))
    assert (method, url) == (expected[0], "http://example.test/api/v2" + expected[1])


@pytest.mark.parametrize("call, expected", [
    (lambda i: i.find_forms("acct"), ("GET", "/form?accountKey=acct")),
    (lambda i: i.find_selected_forms("acct"), ("GET", "/form/selected?accountKey=acct")),
    (lambda i: i.find_form("f1", "acct"), ("GET", "/form/f1?accountKey=acct")),
    (lambda i: i.select_form("f1", "acct"), ("PUT", "/form/f1/select?accountKey=acct")),
    (lambda i: i.deselect_form("f1", "acct"), ("DELETE", "/form/f1/select?accountKey=acct")),
    (lambda i: i.withdraw_form("f1", "acct"), ("POST", "/form/f1/withdraw?accountKey=acct")),
    (lambda i: i.find_form_submissions("f1", "acct"), ("GET", "/form/f1/submissions?accountKey=acct")),
])
def test_form_calls(call, expected):
    impl = InMotionFormsImpl(_session())
    method, url, _, _ = _sent("form", "request_json", lambda: call(impl))
    assert (method, url) == (expected[0], "http://example.test/api/v2" + expected[1])


@pytest.mark.parametrize("call, expected", [
    (lambda i: i.find_asset_types("acct"), ("GET", "/asset/type?accountKey=acct")),
    (lambda i: i.find_assets("acct", "pump"), ("GET", "/asset/?accountKey=acct&typeKey=pump".replace("/?", "?"))),
    (lambda i: i.create_asset("acct", AssetRequestModel(name="P1", typeKey="pump")), ("POST", "/asset?accountKey=acct")),
    (lambda i: i.delete_asset("a1", "acct"), ("DELETE", "/asset/a1?accountKey=acct")),
    (lambda i: i.add_asset_tag("a1", "acct", AssetTagRequestModel(targetKind="site", targetKey="s1", from_=1)),
     ("POST", "/asset/a1/tag?accountKey=acct")),
    (lambda i: i.delete_asset_tag("a1", 7, "acct"), ("DELETE", "/asset/a1/tag/7?accountKey=acct")),
    (lambda i: i.find_assets_at("acct", "site", "s1", "2026-01-01T00:00:00Z", "2026-02-01T00:00:00Z"),
     ("GET", "/asset/at?accountKey=acct&targetKind=site&targetKey=s1&from=2026-01-01T00%3A00%3A00Z&to=2026-02-01T00%3A00%3A00Z")),
])
def test_asset_calls(call, expected):
    impl = InMotionAssetsImpl(_session())
    method, url, _, _ = _sent("asset", "request_json", lambda: call(impl))
    assert (method, url) == (expected[0], "http://example.test/api/v2" + expected[1])


def test_asset_tag_request_sends_from_under_its_api_name():
    impl = InMotionAssetsImpl(_session())
    _, _, body, _ = _sent("asset", "request_json",
                          lambda: impl.add_asset_tag("a1", "acct", AssetTagRequestModel(targetKind="site", targetKey="s1", from_=5)))
    assert '"from":5' in body and "from_" not in body


def test_asset_register_is_loaded_as_yaml():
    impl = InMotionAssetsImpl(_session())
    method, url, body, headers = _sent("asset", "request_json", lambda: impl.load_assets("acct", "types: []\n"))
    assert method == "POST" and url.endswith("/asset/load?accountKey=acct")
    assert body == b"types: []\n" and headers["Content-Type"] == "application/yaml"


def test_asset_register_is_exported_as_text():
    impl = InMotionAssetsImpl(_session())
    with patch("inmotion.asset.request_raw", return_value=b"types: []\n"):
        assert impl.export_assets("acct") == "types: []\n"


def test_ingest_checks_post_yaml():
    impl = InMotionIngestImpl(_session())
    method, url, body, headers = _sent("ingest", "request_json", lambda: impl.validate_job("job: x"))
    assert (method, url) == ("POST", "http://example.test/api/v2/ingest/validate-job")
    assert headers["Content-Type"] == "application/yaml" and body == b"job: x"
    _, url, _, _ = _sent("ingest", "request_json", lambda: impl.validate_mapping("m: 1", "acct"))
    assert url == "http://example.test/api/v2/ingest/acct/validate-mapping"
    _, url, _, _ = _sent("ingest", "request_json", lambda: impl.validate_mapping("m: 1"))
    assert url == "http://example.test/api/v2/ingest/validate-mapping"


@pytest.mark.parametrize("call, expected", [
    (lambda i: i.find_event_form("e1"), ("GET", "/events/e1/form")),
    (lambda i: i.find_event_form_revisions("e1"), ("GET", "/events/e1/form/revisions")),
    (lambda i: i.save_event_form("e1", EventFormAnswersModel(formKey="f", answers={"q": "a"})), ("PUT", "/events/e1/form")),
    (lambda i: i.submit_event_form("e1"), ("POST", "/events/e1/form/submit")),
    (lambda i: i.reopen_event_form("e1"), ("POST", "/events/e1/form/reopen")),
    (lambda i: i.discard_event_form("e1"), ("DELETE", "/events/e1/form")),
    (lambda i: i.pin_event("t1", "e1"), ("PUT", "/events/pin/t1/e1")),
    (lambda i: i.unpin_event("t1", "e1"), ("DELETE", "/events/pin/t1/e1")),
    (lambda i: i.find_event_image("e1"), ("GET", "/events/e1/image")),
    (lambda i: i.delete_event_image("e1"), ("DELETE", "/events/e1/image")),
    (lambda i: i.find_event_table("e1"), ("GET", "/events/e1/table")),
    (lambda i: i.delete_event_table("e1"), ("DELETE", "/events/e1/table")),
    (lambda i: i.find_event_entries(EventEntryFilterModel(accounts=["a"])), ("POST", "/events/entries")),
])
def test_event_calls(call, expected):
    impl = InMotionEventsImpl(_session())
    method, url, _, _ = _sent("event", "request_json", lambda: call(impl))
    assert (method, url) == (expected[0], "http://example.test/api/v2" + expected[1])


def test_event_photo_is_sent_as_bytes_with_its_type():
    impl = InMotionEventsImpl(_session())
    method, url, body, headers = _sent("event", "request_json",
                                       lambda: impl.set_event_image("e1", b"\xff\xd8jpeg", "image/jpeg"))
    assert (method, url) == ("PUT", "http://example.test/api/v2/events/e1/image")
    assert body == b"\xff\xd8jpeg" and headers["Content-Type"] == "image/jpeg"
    _, url, body, headers = _sent("event", "request_json", lambda: impl.inspect_event_image(b"png", "image/png"))
    assert url.endswith("/events/image/inspect") and headers["Content-Type"] == "image/png"


def test_event_table_is_sent_as_csv():
    impl = InMotionEventsImpl(_session())
    method, url, body, headers = _sent("event", "request_json", lambda: impl.set_event_table("e1", "a,b\n1,2\n"))
    assert (method, url) == ("PUT", "http://example.test/api/v2/events/e1/table")
    assert body == b"a,b\n1,2\n" and headers["Content-Type"] == "text/csv"


def test_dataset_surface_extras():
    impl = InMotionDatasetsImpl(_session())
    _, url, _, _ = _sent("datasets", "request_raw", lambda: impl.find_dataset_surface("d1", triangles=5000, frame="local"))
    assert url == "http://example.test/api/v2/datasets/d1/surface?triangles=5000&frame=local"
    method, url, body, _ = _sent("datasets", "request_json", lambda: impl.place_in_dataset_surface(
        "d1", DatasetPlaceRequestModel(points=[DatasetPlaceModel(longitude=115.0, latitude=-32.0)])))
    assert (method, url) == ("POST", "http://example.test/api/v2/datasets/d1/place")
    _, url, _, _ = _sent("datasets", "request_raw", lambda: impl.find_dataset_relief("d1", layer="dem", cells=64))
    assert url == "http://example.test/api/v2/datasets/d1/relief?layer=dem&cells=64"
    _, url, _, _ = _sent("datasets", "request_raw", lambda: impl.find_dataset_positions("d1", "temp", run=2))
    assert url == "http://example.test/api/v2/datasets/d1/positions/temp?run=2"
    assert _sent("datasets", "request_json", lambda: impl.find_dataset_collection("d1"))[:2] == ("GET", "http://example.test/api/v2/datasets/d1/collection")
    assert _sent("datasets", "request_json", lambda: impl.delete_dataset_collection("d1"))[:2] == ("DELETE", "http://example.test/api/v2/datasets/d1/collection")


def test_avatar_calls():
    impl = InMotionUserImpl(_session())
    assert _sent("user", "request_raw", lambda: impl.find_avatar())[:2] == ("GET", "http://example.test/api/v2/user/avatar")
    method, url, body, headers = _sent("user", "request_json", lambda: impl.upload_avatar(b"<svg/>", "image/svg+xml"))
    assert (method, url) == ("PUT", "http://example.test/api/v2/user/avatar")
    assert body == b"<svg/>" and headers["Content-Type"] == "image/svg+xml"
    assert _sent("user", "request_json", lambda: impl.delete_avatar())[:2] == ("DELETE", "http://example.test/api/v2/user/avatar")
