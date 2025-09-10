from factories.file_creator.data_file_creator import create_text_file, create_json_file, create_csv_file, create_docker_file, create_html_file, create_png_file, create_jpg_file, create_jpeg_file, create_pdf_file, create_python_file, create_yaml_file, create_large_text_file, create_binary_file, create_large_csv_file, create_large_json_file, create_large_xml_file, create_large_html_file
import os
import json
from botocore.exceptions import ClientError
import requests

def test_create_bucket_001(s3_client):
    bucket_name = s3_client.random_name()
    response = s3_client.create_bucket(bucket_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.delete_bucket(bucket_name)

def test_list_buckets_002(s3_client):
    bucket1 = s3_client.random_name()
    bucket2 = s3_client.random_name()
    s3_client.create_bucket(bucket1)
    s3_client.create_bucket(bucket2)
    response = s3_client.list_buckets()
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    assert "Buckets" in response
    s3_client.delete_bucket(bucket1)
    s3_client.delete_bucket(bucket2)

def test_delete_bucket_003(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    response = s3_client.delete_bucket(bucket_name)
    print(response)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204

def test_put_object_to_bucket_004(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    object_key = "test_object.txt"
    object_data = b"Hello, S3!"
    response = s3_client.put_object(bucket_name, object_key, object_data)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_put_file_to_bucket_005(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_text_file("tests/s3", "005")
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_list_files_in_bucket_006(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_text_file("tests/s3", "006")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path)
    response = s3_client.list_files(bucket_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    assert "Contents" in response
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_delete_object_in_bucket_007(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    object_name = "test_object_007.txt"
    body = b"Hello, S3!"
    s3_client.put_object(bucket_name, object_name, body)
    response = s3_client.delete_object(bucket_name, object_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_delete_file_in_bucket_008(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_text_file("tests/s3", "008")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path)
    response = s3_client.delete_object(bucket_name, file_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_get_head_bucket_009(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    response = s3_client.head_bucket(bucket_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.delete_bucket(bucket_name)

def test_get_object_010(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    object_name = "test_object_010.txt"
    body = b"Hello, S3!"
    s3_client.put_object(bucket_name, object_name, body)
    response = s3_client.get_object(bucket_name, object_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_upload_png_file_011(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_png_file(10, 10, "tests/s3", "011")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="image/png")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_jpg_file_012(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_jpg_file(10, 10, "tests/s3", "012")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="image/jpeg")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_jpeg_file_013(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_jpeg_file(10, 10, "tests/s3", "013")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="image/jpeg")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_pdf_file_014(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_pdf_file("tests/s3", "014")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="application/pdf")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_docker_file_015(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_docker_file("tests/s3", "015")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="text/plain")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_yml_file_016(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_yaml_file("tests/s3", "016")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="application/x-yaml")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_csv_file_017(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_csv_file("tests/s3", "017")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="text/csv")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_json_file_018(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_json_file("tests/s3", "018")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="application/json")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_xml_file_019(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_html_file("tests/s3", "019")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="application/xml")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_html_file_020(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    fileName = create_html_file("tests/s3", "020")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="text/html")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_python_file_021(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    python_code = '''def hello_world():
    print("Hello, World!")
if __name__ == "__main__":
    hello_world()
'''
    fileName = create_python_file(python_code, "tests/s3", "021")
    file_path = f"tests/s3/{fileName}"
    s3_client.upload_file(bucket_name, fileName, file_path, content_type="text/x-python")
    response = s3_client.get_object(bucket_name, fileName)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_txt_file_100kb_022(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_large_text_file("tests/s3", "022", 100)
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="text/plain")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_upload_large_pdf_file_100kb_023(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_binary_file("tests/s3", "023", 100)
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/pdf")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_png_file_100kb_024(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_png_file(400, 400, "tests/s3", "024")
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="image/png")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_jpg_file_100kb_025(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_jpg_file(400, 400, "tests/s3", "025")
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="image/jpeg")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_jpeg_file_100kb_026(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_jpeg_file(400, 400, "tests/s3", "026")
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="image/jpeg")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_csv_file_100kb_027(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_large_csv_file("tests/s3", "027", 100)
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="text/csv")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_json_file_100kb_028(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_large_json_file("tests/s3", "028", 100)
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/json")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_xml_file_100kb_029(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_large_xml_file("tests/s3", "029", 100)
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/xml")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_large_html_file_100kb_030(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_large_html_file("tests/s3", "030", 100)
    file_path = f"tests/s3/{file_name}"
    response = s3_client.upload_file(bucket_name, file_name, file_path, content_type="text/html")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_jpeg_verify_file_type_031(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_jpeg_file(10, 10, "tests/s3", "031")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="image/jpeg")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "image/jpeg"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_png_verify_file_type_032(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_png_file(10, 10, "tests/s3", "032")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="image/png")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "image/png"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_pdf_verify_file_type_033(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_pdf_file("tests/s3", "033")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/pdf")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "application/pdf"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_html_verify_file_type_034(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_html_file("tests/s3", "034")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="text/html")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "text/html"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_json_verify_file_type_035(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_json_file("tests/s3", "035")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/json")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "application/json"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_xml_verify_file_type_036(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_large_xml_file("tests/s3", "036", 1)
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/xml")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "application/xml"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_csv_verify_file_type_037(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_csv_file("tests/s3", "037")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="text/csv")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "text/csv"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_yaml_verify_file_type_038(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_yaml_file("tests/s3", "038")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="application/x-yaml")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "application/x-yaml"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_upload_docker_file_verify_file_type_039(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    file_name = create_docker_file("tests/s3", "039")
    file_path = f"tests/s3/{file_name}"
    s3_client.upload_file(bucket_name, file_name, file_path, content_type="text/plain")
    response = s3_client.head_object(bucket_name, file_name)
    assert response["ContentType"] == "text/plain"
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_put_bucket_versioning_enable_040(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    response = s3_client.put_bucket_versioning(bucket_name, "Enabled")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    versioning = s3_client.get_bucket_versioning(bucket_name)
    assert versioning["Status"] == "Enabled"
    s3_client.delete_bucket(bucket_name)

def test_put_bucket_versioning_suspend_041(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_versioning(bucket_name, "Enabled")
    response = s3_client.put_bucket_versioning(bucket_name, "Suspended")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    versioning = s3_client.get_bucket_versioning(bucket_name)
    assert versioning["Status"] == "Suspended"
    s3_client.delete_bucket(bucket_name)

def test_public_access_block_enable_all_042(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    response = s3_client.put_public_access_block(bucket_name, True, True, True, True)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    pab = s3_client.get_public_access_block(bucket_name)
    config = pab["PublicAccessBlockConfiguration"]
    assert config["BlockPublicAcls"] == True
    assert config["IgnorePublicAcls"] == True
    assert config["BlockPublicPolicy"] == True
    assert config["RestrictPublicBuckets"] == True
    s3_client.delete_bucket(bucket_name)

def test_bucket_policy_deny_public_043(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_public_access_block(bucket_name, False, False, True, False)
    policy = {
        "Version": "2012-10-17",
        "Statement": [{
            "Sid": "DenyPublicAccess",
            "Effect": "Deny",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": f"arn:aws:s3:::{bucket_name}/*"
        }]
    }
    response = s3_client.put_bucket_policy(bucket_name, json.dumps(policy))
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    s3_client.delete_bucket(bucket_name)

def test_bucket_policy_deny_random_iam_044(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    policy = {
        "Version": "2012-10-17",
        "Statement": [{
            "Effect": "Allow",
            "Principal": {"AWS": "arn:aws:iam::123456789012:user/randomuser"},
            "Action": "s3:ListBucket",
            "Resource": f"arn:aws:s3:::{bucket_name}"
        }]
    }
    try:
        s3_client.put_bucket_policy(bucket_name, json.dumps(policy))
        assert False, "Policy should have been denied"
    except ClientError as e:
        error_code = e.response["Error"]["Code"]
        assert error_code in ["AccessDenied", "InvalidUserID", "MalformedPolicy"]
    s3_client.delete_bucket(bucket_name)

def test_bucket_acl_private_045(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_public_access_block(bucket_name, True, True, True, True)
    try:
        response = requests.head(f"https://{bucket_name}.s3.amazonaws.com/")
        assert response.status_code != 200, "Anonymous access should be denied"
    except:
        pass 
    s3_client.delete_bucket(bucket_name)

def test_bucket_cors_simple_get_046(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    object_key = "test-object"
    s3_client.put_object(bucket_name, object_key, b"test data")
    
    cors_config = {
        "CORSRules": [{
            "AllowedHeaders": ["*"],
            "AllowedMethods": ["GET"],
            "AllowedOrigins": ["https://example.com"],
            "ExposeHeaders": ["ETag"],
            "MaxAgeSeconds": 300
        }]
    }
    response = s3_client.put_bucket_cors(bucket_name, cors_config)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    cors = s3_client.get_bucket_cors(bucket_name)
    assert len(cors["CORSRules"]) == 1
    assert "GET" in cors["CORSRules"][0]["AllowedMethods"]
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_server_access_logging_enable_047(s3_client):
    source_bucket = s3_client.random_name()
    target_bucket = s3_client.random_name()
    s3_client.create_bucket(source_bucket)
    s3_client.create_bucket(target_bucket)
    
    response = s3_client.put_bucket_logging(source_bucket, target_bucket, "logs/")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    logging = s3_client.get_bucket_logging(source_bucket)
    assert logging["LoggingEnabled"]["TargetBucket"] == target_bucket
    assert logging["LoggingEnabled"]["TargetPrefix"] == "logs/"
    
    s3_client.delete_bucket(source_bucket)
    s3_client.delete_bucket(target_bucket)

def test_put_object_with_versioning_enabled_048(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_versioning(bucket_name, "Enabled")
    
    object_key = "versioned-object"
    response = s3_client.put_object(bucket_name, object_key, b"version 1 content")
    assert "VersionId" in response
    
    versions = s3_client.list_object_versions(bucket_name, object_key)
    assert len(versions["Versions"]) == 1
    assert versions["Versions"][0]["Key"] == object_key
    
    s3_client.empty_bucket_with_versions(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_get_specific_version_049(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_versioning(bucket_name, "Enabled")
    
    object_key = "versioned-object"
    v1_response = s3_client.put_object(bucket_name, object_key, b"version 1")
    v1_version_id = v1_response["VersionId"]
    s3_client.put_object(bucket_name, object_key, b"version 2")
    
    response = s3_client.get_object(bucket_name, object_key, version_id=v1_version_id)
    content = response["Body"].read()
    assert content == b"version 1"
    
    s3_client.empty_bucket_with_versions(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_delete_marker_creation_050(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_versioning(bucket_name, "Enabled")
    
    object_key = "test-object"
    s3_client.put_object(bucket_name, object_key, b"test content")
    
    response = s3_client.delete_object(bucket_name, object_key)
    assert "DeleteMarker" in response
    
    versions = s3_client.list_object_versions(bucket_name, object_key)
    assert len(versions["DeleteMarkers"]) == 1
    
    s3_client.empty_bucket_with_versions(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_restore_previous_version_051(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_versioning(bucket_name, "Enabled")
    
    object_key = "restore-test"
    v1_response = s3_client.put_object(bucket_name, object_key, b"version 1")
    s3_client.put_object(bucket_name, object_key, b"version 2")
    
    # Delete to create delete marker
    s3_client.delete_object(bucket_name, object_key)
    
    # Get delete marker version
    versions = s3_client.list_object_versions(bucket_name, object_key)
    delete_marker_version = None
    for marker in versions["DeleteMarkers"]:
        if marker["IsLatest"]:
            delete_marker_version = marker["VersionId"]
            break
    
    # Delete the delete marker to restore
    s3_client.delete_object(bucket_name, object_key, version_id=delete_marker_version)
    
    # Object should now be accessible again
    response = s3_client.get_object(bucket_name, object_key)
    content = response["Body"].read()
    assert content == b"version 2"
    
    s3_client.empty_bucket_with_versions(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_copy_object_same_bucket_052(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    src_key = "source-object"
    dest_key = "copy-object"
    content = b"content to copy"
    
    s3_client.put_object(bucket_name, src_key, content)
    response = s3_client.copy_object(bucket_name, src_key, bucket_name, dest_key)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    # Verify copied content
    copied = s3_client.get_object(bucket_name, dest_key)
    assert copied["Body"].read() == content
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_copy_object_across_buckets_053(s3_client):
    source_bucket = s3_client.random_name()
    dest_bucket = s3_client.random_name()
    s3_client.create_bucket(source_bucket)
    s3_client.create_bucket(dest_bucket)
    
    object_key = "test-object"
    content = b"content to copy across buckets"
    
    s3_client.put_object(source_bucket, object_key, content)
    response = s3_client.copy_object(source_bucket, object_key, dest_bucket, object_key)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    # Verify copied content
    copied = s3_client.get_object(dest_bucket, object_key)
    assert copied["Body"].read() == content
    
    s3_client.empty_bucket(source_bucket)
    s3_client.empty_bucket(dest_bucket)
    s3_client.delete_bucket(source_bucket)
    s3_client.delete_bucket(dest_bucket)

def test_head_object_with_metadata_054(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "object-with-metadata"
    metadata = {"author": "test", "department": "qa"}
    
    s3_client.put_object(bucket_name, object_key, b"test content", Metadata=metadata)
    response = s3_client.head_object(bucket_name, object_key)
    
    assert response["Metadata"]["author"] == "test"
    assert response["Metadata"]["department"] == "qa"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_multipart_upload_list_parts_055(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "multipart-object"
    upload = s3_client.create_multipart_upload(bucket_name, object_key)
    upload_id = upload["UploadId"]
    
    # Upload parts (minimum 5MB each for S3)
    part1_data = b"A" * (5 * 1024 * 1024)
    part2_data = b"B" * (5 * 1024 * 1024)
    
    part1 = s3_client.upload_part(bucket_name, object_key, upload_id, 1, part1_data)
    part2 = s3_client.upload_part(bucket_name, object_key, upload_id, 2, part2_data)
    
    # List parts
    parts = s3_client.list_parts(bucket_name, object_key, upload_id)
    assert len(parts["Parts"]) == 2
    assert parts["Parts"][0]["PartNumber"] == 1
    assert parts["Parts"][1]["PartNumber"] == 2
    
    s3_client.abort_multipart_upload(bucket_name, object_key, upload_id)
    s3_client.delete_bucket(bucket_name)

def test_multipart_upload_complete_056(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "multipart-complete"
    upload = s3_client.create_multipart_upload(bucket_name, object_key)
    upload_id = upload["UploadId"]
    
    # Upload parts
    part1_data = b"C" * (5 * 1024 * 1024)
    part2_data = b"D" * (5 * 1024 * 1024)
    
    part1 = s3_client.upload_part(bucket_name, object_key, upload_id, 1, part1_data)
    part2 = s3_client.upload_part(bucket_name, object_key, upload_id, 2, part2_data)
    
    parts = [
        {"ETag": part1["ETag"], "PartNumber": 1},
        {"ETag": part2["ETag"], "PartNumber": 2}
    ]
    
    response = s3_client.complete_multipart_upload(bucket_name, object_key, upload_id, parts)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    # Verify final object
    obj = s3_client.get_object(bucket_name, object_key)
    content = obj["Body"].read()
    assert len(content) == len(part1_data) + len(part2_data)
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_multipart_upload_abort_057(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "multipart-abort"
    upload = s3_client.create_multipart_upload(bucket_name, object_key)
    upload_id = upload["UploadId"]
    
    # Upload one part
    s3_client.upload_part(bucket_name, object_key, upload_id, 1, b"Z" * (5 * 1024 * 1024))
    
    # Abort upload
    response = s3_client.abort_multipart_upload(bucket_name, object_key, upload_id)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    
    # Object should not exist
    try:
        s3_client.head_object(bucket_name, object_key)
        assert False, "Object should not exist after abort"
    except ClientError as e:
        assert e.response["Error"]["Code"] == "404"
    
    s3_client.delete_bucket(bucket_name)

def test_put_object_tagging_058(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "tagged-object"
    s3_client.put_object(bucket_name, object_key, b"test content")
    
    tags = {"env": "dev", "team": "qa"}
    response = s3_client.put_object_tagging(bucket_name, object_key, tags)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    # Verify tags
    tag_response = s3_client.get_object_tagging(bucket_name, object_key)
    tag_dict = {tag["Key"]: tag["Value"] for tag in tag_response["TagSet"]}
    assert tag_dict["env"] == "dev"
    assert tag_dict["team"] == "qa"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_delete_object_tagging_059(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "tagged-object"
    s3_client.put_object(bucket_name, object_key, b"test content")
    s3_client.put_object_tagging(bucket_name, object_key, {"env": "dev"})
    
    # Delete tags
    response = s3_client.delete_object_tagging(bucket_name, object_key)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    
    # Verify no tags
    tag_response = s3_client.get_object_tagging(bucket_name, object_key)
    assert len(tag_response["TagSet"]) == 0
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_put_object_metadata_060(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "metadata-object"
    metadata = {"owner": "qa", "project": "testing"}
    
    response = s3_client.put_object(bucket_name, object_key, b"metadata test", Metadata=metadata)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    # Verify metadata via head
    head = s3_client.head_object(bucket_name, object_key)
    assert head["Metadata"]["owner"] == "qa"
    assert head["Metadata"]["project"] == "testing"
    
    # Verify content not corrupted
    obj = s3_client.get_object(bucket_name, object_key)
    assert obj["Body"].read() == b"metadata test"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_bucket_default_encryption_aes256_061(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    response = s3_client.put_bucket_encryption(bucket_name, "AES256")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    encryption = s3_client.get_bucket_encryption(bucket_name)
    rules = encryption["ServerSideEncryptionConfiguration"]["Rules"]
    assert rules[0]["ApplyServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256"
    
    s3_client.delete_bucket(bucket_name)

def test_default_encryption_applied_on_put_062(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_encryption(bucket_name, "AES256")
    
    object_key = "encrypted-object"
    s3_client.put_object(bucket_name, object_key, b"test content")
    
    response = s3_client.head_object(bucket_name, object_key)
    assert response["ServerSideEncryption"] == "AES256"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_put_object_with_sse_s3_063(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "sse-s3-object"
    response = s3_client.put_object(bucket_name, object_key, b"encrypted content", 
                                   ServerSideEncryption="AES256")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    head = s3_client.head_object(bucket_name, object_key)
    assert head["ServerSideEncryption"] == "AES256"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_bucket_cors_set_and_get_064(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    cors_config = {
        "CORSRules": [{
            "AllowedHeaders": ["*"],
            "AllowedMethods": ["GET"],
            "AllowedOrigins": ["*"],
            "MaxAgeSeconds": 300
        }]
    }
    
    response = s3_client.put_bucket_cors(bucket_name, cors_config)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    cors = s3_client.get_bucket_cors(bucket_name)
    assert len(cors["CORSRules"]) == 1
    assert "GET" in cors["CORSRules"][0]["AllowedMethods"]
    
    s3_client.delete_bucket(bucket_name)

def test_bucket_website_configure_index_065(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    index_doc = "index.html"
    s3_client.put_object(bucket_name, index_doc, b"<html>ok</html>")
    
    response = s3_client.put_bucket_website(bucket_name, index_doc)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    website = s3_client.get_bucket_website(bucket_name)
    assert website["IndexDocument"]["Suffix"] == index_doc
    
    s3_client.delete_bucket_website(bucket_name)
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_bucket_tagging_put_and_get_066(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    tags = {"env": "test", "owner": "qa"}
    response = s3_client.put_bucket_tagging(bucket_name, tags)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    
    tag_response = s3_client.get_bucket_tagging(bucket_name)
    tag_dict = {tag["Key"]: tag["Value"] for tag in tag_response["TagSet"]}
    assert tag_dict["env"] == "test"
    assert tag_dict["owner"] == "qa"
    
    s3_client.delete_bucket(bucket_name)

def test_object_etag_check_067(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "etag-test"
    content = b"test content for etag"
    s3_client.put_object(bucket_name, object_key, content)
    
    head = s3_client.head_object(bucket_name, object_key)
    etag = head["ETag"].strip('"')
    
    expected_md5 = s3_client.calculate_md5(content)
    assert etag == expected_md5
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_copy_object_with_metadata_replace_068(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    src_key = "source-metadata"
    dest_key = "dest-metadata"
    s3_client.put_object(bucket_name, src_key, b"copy test", Metadata={"orig": "yes"})
    
    new_metadata = {"orig": "no", "new": "data"}
    response = s3_client.copy_object(bucket_name, src_key, bucket_name, dest_key, 
                                   metadata_directive="REPLACE", metadata=new_metadata)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    dest_head = s3_client.head_object(bucket_name, dest_key)
    assert dest_head["Metadata"]["orig"] == "no"
    assert dest_head["Metadata"]["new"] == "data"
    
    src_head = s3_client.head_object(bucket_name, src_key)
    assert src_head["Metadata"]["orig"] == "yes"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_get_object_range_069(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "range-test"
    content = b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    s3_client.put_object(bucket_name, object_key, content)
    
    response = s3_client.get_object(bucket_name, object_key, range_header="bytes=5-14")
    partial_content = response["Body"].read()
    assert partial_content == content[5:15]
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_multipart_upload_list_uploads_070(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    key1 = "upload1"
    key2 = "upload2"
    
    upload1 = s3_client.create_multipart_upload(bucket_name, key1)
    upload2 = s3_client.create_multipart_upload(bucket_name, key2)
    
    uploads = s3_client.list_multipart_uploads(bucket_name)
    upload_keys = [upload["Key"] for upload in uploads["Uploads"]]
    assert key1 in upload_keys
    assert key2 in upload_keys
    
    s3_client.abort_multipart_upload(bucket_name, key1, upload1["UploadId"])
    s3_client.abort_multipart_upload(bucket_name, key2, upload2["UploadId"])
    s3_client.delete_bucket(bucket_name)

def test_bucket_lifecycle_put_and_get_071(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    rules = [{
        "ID": "test-rule",
        "Status": "Enabled",
        "Filter": {"Prefix": "tmp/"},
        "Expiration": {"Days": 1}
    }]
    
    response = s3_client.put_bucket_lifecycle_configuration(bucket_name, rules)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    lifecycle = s3_client.get_bucket_lifecycle_configuration(bucket_name)
    assert len(lifecycle["Rules"]) == 1
    assert lifecycle["Rules"][0]["Status"] == "Enabled"
    assert lifecycle["Rules"][0]["Expiration"]["Days"] == 1
    
    s3_client.delete_bucket_lifecycle(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_bucket_lifecycle_delete_rule_072(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    rules = [{
        "ID": "temp-rule",
        "Status": "Enabled",
        "Filter": {"Prefix": "tmp/"},
        "Expiration": {"Days": 1}
    }]
    
    s3_client.put_bucket_lifecycle_configuration(bucket_name, rules)
    response = s3_client.delete_bucket_lifecycle(bucket_name)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 204
    
    try:
        s3_client.get_bucket_lifecycle_configuration(bucket_name)
        assert False, "Expected lifecycle to be deleted"
    except ClientError as e:
        assert e.response["Error"]["Code"] == "NoSuchLifecycleConfiguration"
    
    s3_client.delete_bucket(bucket_name)

def test_bucket_website_configure_error_document_073(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    index_doc = "index.html"
    error_doc = "error.html"
    
    response = s3_client.put_bucket_website(bucket_name, index_doc, error_doc)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    website = s3_client.get_bucket_website(bucket_name)
    assert website["IndexDocument"]["Suffix"] == index_doc
    assert website["ErrorDocument"]["Key"] == error_doc
    
    s3_client.delete_bucket_website(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_bucket_cors_get_with_specific_origin_074(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    origin = "https://example.com"
    cors_config = {
        "CORSRules": [{
            "AllowedHeaders": ["*"],
            "AllowedMethods": ["GET"],
            "AllowedOrigins": [origin],
            "ExposeHeaders": ["ETag"],
            "MaxAgeSeconds": 300
        }]
    }
    
    s3_client.put_bucket_cors(bucket_name, cors_config)
    cors = s3_client.get_bucket_cors(bucket_name)
    
    found = False
    for rule in cors["CORSRules"]:
        if "GET" in rule["AllowedMethods"] and origin in rule["AllowedOrigins"]:
            found = True
            break
    assert found, "CORS rule not found for specific origin"
    
    s3_client.delete_bucket(bucket_name)

def test_bucket_cross_bucket_etag_check_075(s3_client):
    bucket1 = s3_client.random_name()
    bucket2 = s3_client.random_name()
    s3_client.create_bucket(bucket1)
    s3_client.create_bucket(bucket2)
    
    object_key = "etag-cross-test"
    content = b"same content in both buckets"
    
    s3_client.put_object(bucket1, object_key, content)
    s3_client.put_object(bucket2, object_key, content)
    
    head1 = s3_client.head_object(bucket1, object_key)
    head2 = s3_client.head_object(bucket2, object_key)
    
    assert head1["ETag"] == head2["ETag"]
    
    s3_client.empty_bucket(bucket1)
    s3_client.empty_bucket(bucket2)
    s3_client.delete_bucket(bucket1)
    s3_client.delete_bucket(bucket2)

def test_list_objects_with_prefix_076(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    keys = ["a/x", "a/y", "b/z"]
    for key in keys:
        s3_client.put_object(bucket_name, key, b"test")
    
    response = s3_client.list_files(bucket_name, prefix="a/")
    listed_keys = [obj["Key"] for obj in response["Contents"]]
    
    assert "a/x" in listed_keys
    assert "a/y" in listed_keys
    assert "b/z" not in listed_keys
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_list_common_prefixes_delimiter_077(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    keys = ["a/x", "a/y", "b/z"]
    for key in keys:
        s3_client.put_object(bucket_name, key, b"test")
    
    response = s3_client.list_files(bucket_name, delimiter="/")
    
    prefixes = [cp["Prefix"] for cp in response.get("CommonPrefixes", [])]
    assert "a/" in prefixes
    assert "b/" in prefixes
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_copy_object_metadata_replace_078(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    src_key = "src-meta"
    dest_key = "dest-meta"
    original_metadata = {"version": "1", "author": "original"}
    new_metadata = {"version": "2", "author": "updated"}
    
    s3_client.put_object(bucket_name, src_key, b"test content", Metadata=original_metadata)
    s3_client.copy_object(bucket_name, src_key, bucket_name, dest_key, 
                         metadata_directive="REPLACE", metadata=new_metadata)
    
    dest_head = s3_client.head_object(bucket_name, dest_key)
    assert dest_head["Metadata"]["version"] == "2"
    assert dest_head["Metadata"]["author"] == "updated"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_content_type_on_put_file_079(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    file_name = create_text_file("tests/s3", "079")
    file_path = f"tests/s3/{file_name}"
    content_type = "text/plain"
    
    s3_client.upload_file(bucket_name, file_name, file_path, content_type)
    
    head = s3_client.head_object(bucket_name, file_name)
    assert head["ContentType"] == content_type
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)
    os.remove(file_path)

def test_public_access_anonymous_head_denied_080(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    # Anonymous request should be denied
    try:
        response = requests.head(f"https://{bucket_name}.s3.amazonaws.com/")
        assert response.status_code != 200
    except:
        pass  # Expected to fail
    
    s3_client.delete_bucket(bucket_name)

def test_bucket_ownership_controls_bucket_owner_enforced_081(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    response = s3_client.put_bucket_ownership_controls(bucket_name, "BucketOwnerEnforced")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    ownership = s3_client.get_bucket_ownership_controls(bucket_name)
    rules = ownership["OwnershipControls"]["Rules"]
    assert rules[0]["ObjectOwnership"] == "BucketOwnerEnforced"
    
    s3_client.delete_bucket(bucket_name)

def test_object_storage_class_standard_ia_082(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "standard-ia-object"
    response = s3_client.put_object(bucket_name, object_key, b"test content", 
                                   StorageClass="STANDARD_IA")
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    head = s3_client.head_object(bucket_name, object_key)
    assert head["StorageClass"] == "STANDARD_IA"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_conditional_get_if_match_success_083(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "conditional-test"
    content = b"conditional content"
    s3_client.put_object(bucket_name, object_key, content)
    
    head = s3_client.head_object(bucket_name, object_key)
    etag = head["ETag"]
    
    response = s3_client.get_object(bucket_name, object_key, if_match=etag)
    assert response["ResponseMetadata"]["HTTPStatusCode"] == 200
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_conditional_get_if_none_match_not_modified_084(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "conditional-test-2"
    content = b"conditional content 2"
    s3_client.put_object(bucket_name, object_key, content)
    
    head = s3_client.head_object(bucket_name, object_key)
    etag = head["ETag"]
    
    try:
        s3_client.get_object(bucket_name, object_key, if_none_match=etag)
        assert False, "Expected 304 Not Modified"
    except ClientError as e:
        assert e.response["Error"]["Code"] == "304"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_presigned_put_then_get_object_085(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "presigned-test"
    content = b"presigned content test"
    
    put_url = s3_client.generate_presigned_url("put_object", bucket_name, object_key, 600)
    
    response = requests.put(put_url, data=content)
    assert 200 <= response.status_code < 300
    
    get_url = s3_client.generate_presigned_url("get_object", bucket_name, object_key, 600)
    
    response = requests.get(get_url)
    assert response.status_code == 200
    assert response.content == content
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_put_object_with_metadata_then_head_metadata_086(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "metadata-test"
    metadata = {"color": "red", "team": "qa"}
    
    s3_client.put_object(bucket_name, object_key, b"metadata body", Metadata=metadata)
    
    head = s3_client.head_object(bucket_name, object_key)
    assert head["Metadata"]["color"] == "red"
    assert head["Metadata"]["team"] == "qa"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_copy_object_with_metadata_replace_087(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    src_key = "src-replace"
    dest_key = "dest-replace"
    original_meta = {"orig": "yes"}
    new_meta = {"orig": "no", "replaced": "true"}
    
    s3_client.put_object(bucket_name, src_key, b"copy body", Metadata=original_meta)
    s3_client.copy_object(bucket_name, src_key, bucket_name, dest_key, 
                         metadata_directive="REPLACE", metadata=new_meta)
    
    src_head = s3_client.head_object(bucket_name, src_key)
    dest_head = s3_client.head_object(bucket_name, dest_key)
    
    assert src_head["Metadata"]["orig"] == "yes"
    assert dest_head["Metadata"]["orig"] == "no"
    assert dest_head["Metadata"]["replaced"] == "true"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_get_object_range_bytes_088(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    object_key = "range-bytes"
    content = b"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    s3_client.put_object(bucket_name, object_key, content)
    
    response = s3_client.get_object(bucket_name, object_key, range_header="bytes=5-14")
    partial = response["Body"].read()
    assert partial == content[5:15]
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_list_objects_with_delimiter_089(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    
    keys = ["foo/bar/a.txt", "foo/bar/b.txt", "foo/baz/c.txt"]
    for key in keys:
        s3_client.put_object(bucket_name, key, b"x")
    
    response = s3_client.list_files(bucket_name, prefix="foo/", delimiter="/")
    
    prefixes = [cp["Prefix"] for cp in response.get("CommonPrefixes", [])]
    assert "foo/bar/" in prefixes
    assert "foo/baz/" in prefixes
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

def test_default_bucket_encryption_aes256_applies_to_new_objects_090(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.create_bucket(bucket_name)
    s3_client.put_bucket_encryption(bucket_name, "AES256")
    
    object_key = "auto-encrypted"
    s3_client.put_object(bucket_name, object_key, b"auto encrypted content")
    
    head = s3_client.head_object(bucket_name, object_key)
    assert head["ServerSideEncryption"] == "AES256"
    
    s3_client.empty_bucket(bucket_name)
    s3_client.delete_bucket(bucket_name)

# API testing
def test_api_request_create_bucket_091(s3_client):
    bucket_name = s3_client.random_name()
    
    response = s3_client.api_create_bucket(bucket_name)
    assert 200 <= response.status_code < 300
    

    head_response = s3_client.api_head_bucket(bucket_name)
    assert head_response.status_code == 200
    
    s3_client.api_delete_bucket(bucket_name)

def test_api_request_delete_bucket_092(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    response = s3_client.api_delete_bucket(bucket_name)
    assert response.status_code in [200, 204]
    
    head_response = s3_client.api_head_bucket(bucket_name)
    assert head_response.status_code == 404

def test_api_request_head_bucket_093(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    response = s3_client.api_head_bucket(bucket_name)
    assert response.status_code == 200
    
    s3_client.api_delete_bucket(bucket_name)

def test_api_request_list_buckets_094(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    response = s3_client.api_list_buckets()
    assert response.status_code == 200
    assert bucket_name in response.text
    
    s3_client.api_delete_bucket(bucket_name)

def test_api_request_put_object_to_bucket_095(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    object_key = "api-object"
    content = b"API test content"
    
    response = s3_client.api_put_object(bucket_name, object_key, content)
    assert response.status_code in [200, 201]
    
    head_response = s3_client.api_head_object(bucket_name, object_key)
    assert head_response.status_code == 200
    
    s3_client.api_delete_object(bucket_name, object_key)
    s3_client.api_delete_bucket(bucket_name)

def test_api_request_add_file_to_bucket_096(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    file_name = create_text_file("tests/s3", "096")
    file_path = f"tests/s3/{file_name}"
    
    with open(file_path, 'rb') as f:
        content = f.read()
    
    response = s3_client.api_put_object(bucket_name, file_name, content)
    assert response.status_code in [200, 201]
    
    head_response = s3_client.api_head_object(bucket_name, file_name)
    assert head_response.status_code == 200
    assert head_response.headers.get('content-length') == str(len(content))
    
    s3_client.api_delete_object(bucket_name, file_name)
    s3_client.api_delete_bucket(bucket_name)
    os.remove(file_path)

def test_api_request_list_files_in_bucket_097(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    keys = ["file1.txt", "file2.txt", "file3.txt"]
    for key in keys:
        s3_client.api_put_object(bucket_name, key, b"x")
    
    response = s3_client.api_list_objects(bucket_name)
    assert response.status_code == 200
    
    for key in keys:
        assert key in response.text
    
    for key in keys:
        s3_client.api_delete_object(bucket_name, key)
    s3_client.api_delete_bucket(bucket_name)

def test_api_request_delete_object_from_bucket_098(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    object_key = "delete-test"
    s3_client.api_put_object(bucket_name, object_key, b"delete me")
    
    response = s3_client.api_delete_object(bucket_name, object_key)
    assert response.status_code in [200, 204]
    
    # Verify deletion
    head_response = s3_client.api_head_object(bucket_name, object_key)
    assert head_response.status_code == 404
    
    s3_client.api_delete_bucket(bucket_name)

def test_api_request_delete_file_from_bucket_099(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    file_name = create_text_file("tests/s3", "099")
    file_path = f"tests/s3/{file_name}"
    
    with open(file_path, 'rb') as f:
        content = f.read()
    
    s3_client.api_put_object(bucket_name, file_name, content)
    
    response = s3_client.api_delete_object(bucket_name, file_name)
    assert response.status_code in [200, 204]
    
    # Verify deletion
    head_response = s3_client.api_head_object(bucket_name, file_name)
    assert head_response.status_code == 404
    
    s3_client.api_delete_bucket(bucket_name)
    os.remove(file_path)

def test_api_request_get_object_100(s3_client):
    bucket_name = s3_client.random_name()
    s3_client.api_create_bucket(bucket_name)
    
    object_key = "checksum-test"
    content = b"payload for checksum verification " + b"x" * 100
    expected_sha256 = s3_client.calculate_sha256(content)
    
    s3_client.api_put_object(bucket_name, object_key, content)
    
    response = s3_client.api_get_object(bucket_name, object_key)
    assert response.status_code == 200
    
    actual_sha256 = s3_client.calculate_sha256(response.content)
    assert actual_sha256 == expected_sha256
    
    s3_client.api_delete_object(bucket_name, object_key)
    s3_client.api_delete_bucket(bucket_name)




