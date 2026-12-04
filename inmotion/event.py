from inmotion.api import InMotionEvents, InMotionSession
from inmotion.models import (
    DataStreamFilterModel,
    DataStreamSummaryModel,
    EventCreatorModel,
    EventDetailsModel,
    EventLocationSummaryModel,
    EventNearbyFilterModel,
    EventUpdateModel,
    EventEntryFilterModel,
    EventEntryModel,
    EventFormAnswersModel,
    EventFormModel,
    EventFormRevisionModel,
    EventImageInspectionModel,
    EventImageModel,
)
from inmotion.utils import binary_headers, request_json, request_raw, stringify, stringify_model


class InMotionEventsImpl(InMotionEvents):

    def __init__(self, session: InMotionSession):
        self._session = session
        self._prefix_path = f"{session.base_url}{session.api_path}/events"

    def create_event(self, event: EventCreatorModel) -> EventDetailsModel:
        event_data = stringify(event)
        return request_json('POST', self._prefix_path,
                             self._session.build_headers(content=event_data),
                             event_data,
                             'Failed to create event',
                             EventDetailsModel)

    def update_event(self, key: str, event: EventUpdateModel) -> EventDetailsModel:
        event_data = stringify(event)
        return request_json('PUT', f"{self._prefix_path}/{key}",
                             self._session.build_headers(content=event_data),
                             event_data,
                             'Failed to update event',
                             EventDetailsModel)

    def find_event(self, key: str) -> EventDetailsModel:
        return request_json('GET', f"{self._prefix_path}/{key}",
                             self._session.build_headers(content=''),
                             '',
                             'Failed to retrieve event',
                             EventDetailsModel)

    def delete_event(self, key: str) -> None:
        request_json('DELETE', f"{self._prefix_path}/{key}",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to delete event')

    def unlock_event(self, key: str) -> None:
        request_json('POST', f"{self._prefix_path}/{key}/unlock",
                     self._session.build_headers(content=''),
                     '',
                     'Failed to unlock event')

    def find_events(self, data_stream_filter: DataStreamFilterModel) -> list[DataStreamSummaryModel]:
        filter_data = stringify(data_stream_filter)
        return request_json('POST', f"{self._prefix_path}/search",
                             self._session.build_headers(content=filter_data),
                             filter_data,
                             'Failed to find events',
                             DataStreamSummaryModel, many=True)

    def find_nearby_events(self, nearby_filter: EventNearbyFilterModel) -> list[EventLocationSummaryModel]:
        filter_data = stringify(nearby_filter)
        return request_json('POST', f"{self._prefix_path}/nearby",
                             self._session.build_headers(content=filter_data),
                             filter_data,
                             'Failed to find nearby events',
                             EventLocationSummaryModel, many=True)

    def _call(self, method: str, path: str, error: str, body=None, model=None, many: bool = False):
        data = '' if body is None else stringify_model(body)
        return request_json(method, f"{self._prefix_path}{path}", self._session.build_headers(content=data), data,
                             error, model, many=many)

    def find_event_entries(self, request: EventEntryFilterModel) -> list[EventEntryModel]:
        return self._call('POST', '/entries', 'Failed to list events', request, EventEntryModel, many=True)

    def find_event_form(self, key: str) -> EventFormModel:
        return self._call('GET', f"/{key}/form", 'Failed to find the form of the event', model=EventFormModel)

    def find_event_form_revisions(self, key: str) -> list[EventFormRevisionModel]:
        return self._call('GET', f"/{key}/form/revisions", 'Failed to find the form history of the event',
                          model=EventFormRevisionModel, many=True)

    def save_event_form(self, key: str, answers: EventFormAnswersModel) -> EventFormModel:
        return self._call('PUT', f"/{key}/form", 'Failed to save the form answers of the event', answers,
                          EventFormModel)

    def submit_event_form(self, key: str) -> EventFormModel:
        return self._call('POST', f"/{key}/form/submit", 'Failed to submit the form of the event', model=EventFormModel)

    def reopen_event_form(self, key: str) -> EventFormModel:
        return self._call('POST', f"/{key}/form/reopen", 'Failed to reopen the form of the event', model=EventFormModel)

    def discard_event_form(self, key: str) -> None:
        self._call('DELETE', f"/{key}/form", 'Failed to discard the form draft of the event')

    def pin_event(self, host_key: str, key: str) -> None:
        self._call('PUT', f"/pin/{host_key}/{key}", 'Failed to pin the event')

    def unpin_event(self, host_key: str, key: str) -> None:
        self._call('DELETE', f"/pin/{host_key}/{key}", 'Failed to unpin the event')

    def inspect_event_image(self, image: bytes, content_type: str = 'image/jpeg') -> EventImageInspectionModel:
        return request_json('POST', f"{self._prefix_path}/image/inspect", binary_headers(self._session, image, content_type),
                             image, 'Failed to inspect the photo', EventImageInspectionModel)

    def set_event_image(self, key: str, image: bytes, content_type: str = 'image/jpeg') -> EventImageModel:
        return request_json('PUT', f"{self._prefix_path}/{key}/image", binary_headers(self._session, image, content_type),
                             image, 'Failed to set the photo of the event', EventImageModel)

    def find_event_image(self, key: str) -> EventImageModel:
        return self._call('GET', f"/{key}/image", 'Failed to find the photo of the event', model=EventImageModel)

    def find_event_image_rendition(self, key: str, rendition: str) -> bytes:
        return request_raw('GET', f"{self._prefix_path}/{key}/image/{rendition}", self._session.build_headers(content=''),
                           '', 'Failed to retrieve the picture of the event photo')

    def delete_event_image(self, key: str) -> None:
        self._call('DELETE', f"/{key}/image", 'Failed to delete the photo of the event')

    def set_event_table(self, key: str, csv: str | bytes) -> dict:
        data = csv.encode('utf-8') if isinstance(csv, str) else csv
        return request_json('PUT', f"{self._prefix_path}/{key}/table", binary_headers(self._session, data, 'text/csv'),
                             data, 'Failed to set the table of the event')

    def set_event_table_layout(self, key: str, layout: dict) -> dict:
        data = stringify(layout)
        return request_json('PUT', f"{self._prefix_path}/{key}/table/layout", self._session.build_headers(content=data),
                             data, 'Failed to set the layout of the event table')

    def find_event_table(self, key: str) -> dict:
        return self._call('GET', f"/{key}/table", 'Failed to find the table of the event')

    def open_event_table(self, key: str) -> bytes:
        return request_raw('GET', f"{self._prefix_path}/{key}/table/data", self._session.build_headers(content=''), '',
                           'Failed to open the table of the event')

    def delete_event_table(self, key: str) -> None:
        self._call('DELETE', f"/{key}/table", 'Failed to delete the table of the event')
