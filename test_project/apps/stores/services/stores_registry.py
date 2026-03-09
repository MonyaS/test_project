from .dummy_store_service import DummyStoreService
from .fake_store_service import FakeStoreService

SERVICES = [DummyStoreService, FakeStoreService]
SERVICE_MAP = {svc.link: svc for svc in SERVICES}