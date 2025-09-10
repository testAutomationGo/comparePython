import pytest
from tests.clients.s3_client import S3Client

@pytest.fixture(scope="session")
def s3_client():
    return S3Client()