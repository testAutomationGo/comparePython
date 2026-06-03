# Python-Test-Framework — AWS S3 API Test Framework

A `pytest`-based automated test framework that exercises the **Amazon S3 API** end to end.
It validates S3 behaviour through both the high-level **boto3** client and **raw, SigV4-signed REST
requests**, covering bucket lifecycle, object operations, file-type handling, versioning, security
controls, encryption, multipart uploads, tagging, lifecycle rules, static website hosting, and more.

> ⚠️ These tests run against **real AWS S3** (they create and delete real buckets/objects). They are
> not mocked. Running them requires valid AWS credentials and will incur AWS API calls.

## Features

- **100 test cases** spanning the major S3 surface area.
- Two testing approaches in one suite:
  - **boto3** client wrapper ([`S3Client`](tests/clients/s3_client.py)) for high-level operations.
  - **Raw REST API** calls with hand-rolled **AWS Signature Version 4** signing, for direct
    HTTP-level verification (`api_*` methods).
- A **test-data factory** ([`data_file_creator.py`](tests/factories/file_creator/data_file_creator.py))
  that generates files on demand: text, JSON, CSV, XML, YAML, HTML, PNG/JPG/JPEG, PDF, Python,
  Dockerfile, plus large/binary files of arbitrary size.
- **HTML** and **Allure** reporting, **coverage** measurement, and **parallel** execution via
  `pytest-xdist`.

## What's covered

| Area | Examples |
| --- | --- |
| Bucket lifecycle | create, list, delete, head bucket |
| Object operations | put, get, head, delete, copy (same/cross-bucket), byte-range GET, conditional GET (`If-Match`/`If-None-Match`) |
| File-type uploads | txt, json, csv, xml, yaml, html, png, jpg, jpeg, pdf, python, Dockerfile — incl. `Content-Type` verification |
| Large / binary files | 100 KB+ text, csv, json, xml, html, binary, image uploads |
| Versioning | enable/suspend, version listing, delete markers, restore previous version |
| Security & access | public access block, bucket policies, anonymous-access denial, ownership controls |
| Encryption | default bucket encryption (AES256), SSE-S3 on put |
| Multipart uploads | create, upload parts, list parts, complete, abort, list uploads |
| Tagging | object & bucket tagging put/get/delete |
| Lifecycle & website | lifecycle rules put/get/delete, static website index/error docs |
| CORS, logging, metadata, ETag/MD5 | CORS config, server access logging, custom metadata, ETag-vs-MD5 checks |
| Raw REST API (SigV4) | create/delete bucket, put/get/delete/head object, list objects & buckets |

## Project layout

```
Python-Test-Framework/
├── pyproject.toml                 # pytest configuration & markers
├── requirements.txt               # Python dependencies
├── reports/
│   └── report.html                # generated pytest-html report
└── tests/
    ├── conftest.py                # session-scoped `s3_client` fixture
    ├── clients/
    │   └── s3_client.py           # S3Client: boto3 wrapper + raw SigV4 REST methods
    ├── factories/
    │   └── file_creator/
    │       └── data_file_creator.py   # on-demand test-file generators
    └── s3/
        └── test_s3_01.py          # 100 S3 test cases
```

## Prerequisites

- **Python 3.13** (the suite was developed/run against CPython 3.13).
- An **AWS account** with credentials permitted to manage S3 buckets and objects.

## Installation

```powershell
# (recommended) create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt
```

> **Note:** the tests import `boto3`, `botocore`, `Pillow` (PIL), and `reportlab` in addition to the
> packages listed in [`requirements.txt`](requirements.txt). If they aren't already present, install
> them too:
>
> ```powershell
> pip install boto3 pillow reportlab
> ```

## Configuration

Credentials and region are read from environment variables by
[`S3Client`](tests/clients/s3_client.py):

| Variable | Purpose | Default |
| --- | --- | --- |
| `AWS_ACCESS_KEY_ID` | AWS access key | — (required) |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key | — (required) |
| `AWS_REGION` | Target region | `us-east-1` |

```powershell
$env:AWS_ACCESS_KEY_ID    = "AKIA..."
$env:AWS_SECRET_ACCESS_KEY = "..."
$env:AWS_REGION           = "us-east-1"
```

## Running the tests

```powershell
# run the full suite (quiet, with short test summary — see addopts in pyproject.toml)
pytest

# run a single test
pytest tests/s3/test_s3_01.py::test_create_bucket_001

# run in parallel across CPUs
pytest -n auto

# with coverage
pytest --cov=tests --cov-report=term-missing
```

### HTML report

```powershell
pytest --html=reports/report.html --self-contained-html
```

### Allure report

```powershell
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

## Markers

The following markers are declared in [`pyproject.toml`](pyproject.toml) for organising the suite:
`smoke`, `regression`, `api`, `s3`. Filter with `-m`, e.g. `pytest -m smoke`.

## How it works

- [`conftest.py`](tests/conftest.py) exposes a session-scoped `s3_client` fixture wrapping
  [`S3Client`](tests/clients/s3_client.py).
- Each test creates a uniquely named bucket (`test-<uuid>`), performs its operations, asserts on the
  S3 response, then **cleans up** by emptying and deleting the bucket (and removing any local files
  it generated).
- File-based tests use the factory in
  [`data_file_creator.py`](tests/factories/file_creator/data_file_creator.py) to produce the input
  files at runtime.

## Notes & caveats

- Tests hit live AWS — failures partway through a test may occasionally leave orphaned buckets/objects;
  check your account if a run is interrupted.
- The raw-REST tests implement SigV4 signing manually for protocol-level coverage and are a useful
  reference for how S3 request signing works.
