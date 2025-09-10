import os
import uuid
import hashlib
import hmac
from datetime import datetime
from urllib.parse import urlencode, quote
import json
import requests
import boto3

class S3Client:

    def __init__(self, region=None):
        self.region = region or os.getenv("AWS_REGION", "us-east-1")
        self.aws_access_key_id = os.getenv("AWS_ACCESS_KEY_ID")
        self.aws_secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY")
        
        self.s3 = boto3.client(
            "s3",
            region_name=self.region,
            aws_access_key_id=self.aws_access_key_id,
            aws_secret_access_key=self.aws_secret_access_key,
        )
    
    def create_bucket(self, bucket_name):
        if self.region != "us-east-1":
            return self.s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={'LocationConstraint': self.region}
            )
        return self.s3.create_bucket(Bucket=bucket_name)
    
    def list_buckets(self):
        return self.s3.list_buckets()
    
    def delete_bucket(self, bucket_name):
        return self.s3.delete_bucket(Bucket=bucket_name)
    
    def empty_bucket(self, bucket_name):
        paginator = self.s3.get_paginator("list_objects_v2")
        for page in paginator.paginate(Bucket=bucket_name):
            if "Contents" in page:
                delete_keys = {"Objects": [{"Key": obj["Key"]} for obj in page["Contents"]]}
                self.s3.delete_objects(Bucket=bucket_name, Delete=delete_keys)
    
    def empty_bucket_with_versions(self, bucket_name):
        paginator = self.s3.get_paginator("list_object_versions")
        for page in paginator.paginate(Bucket=bucket_name):
            delete_keys = {"Objects": []}
            if "Versions" in page:
                for version in page["Versions"]:
                    delete_keys["Objects"].append({
                        "Key": version["Key"],
                        "VersionId": version["VersionId"]
                    })
            if "DeleteMarkers" in page:
                for marker in page["DeleteMarkers"]:
                    delete_keys["Objects"].append({
                        "Key": marker["Key"],
                        "VersionId": marker["VersionId"]
                    })
            if delete_keys["Objects"]:
                self.s3.delete_objects(Bucket=bucket_name, Delete=delete_keys)
    
    def put_object(self, bucket_name, key, body, **kwargs):
        return self.s3.put_object(Bucket=bucket_name, Key=key, Body=body, **kwargs)
    
    def upload_file(self, bucket_name, key, file_path, content_type="application/octet-stream"):
        extra = {"ContentType": content_type} if content_type else None
        if extra:
            self.s3.upload_file(file_path, bucket_name, key, ExtraArgs=extra)
        else:
            self.s3.upload_file(file_path, bucket_name, key)
        return self.s3.head_object(Bucket=bucket_name, Key=key)
    
    def list_files(self, bucket_name, prefix=None, delimiter=None):
        params = {"Bucket": bucket_name}
        if prefix:
            params["Prefix"] = prefix
        if delimiter:
            params["Delimiter"] = delimiter
        return self.s3.list_objects_v2(**params)
    
    def delete_object(self, bucket_name, key, version_id=None):
        params = {"Bucket": bucket_name, "Key": key}
        if version_id:
            params["VersionId"] = version_id
        return self.s3.delete_object(**params)
    
    def get_object(self, bucket_name, key, version_id=None, range_header=None, if_match=None, if_none_match=None):
        params = {"Bucket": bucket_name, "Key": key}
        if version_id:
            params["VersionId"] = version_id
        if range_header:
            params["Range"] = range_header
        if if_match:
            params["IfMatch"] = if_match
        if if_none_match:
            params["IfNoneMatch"] = if_none_match
        return self.s3.get_object(**params)
    
    def head_bucket(self, bucket_name):
        return self.s3.head_bucket(Bucket=bucket_name)
    
    def head_object(self, bucket_name, key):
        return self.s3.head_object(Bucket=bucket_name, Key=key)
    
    def copy_object(self, source_bucket, source_key, dest_bucket, dest_key, metadata_directive="COPY", metadata=None):
        copy_source = {"Bucket": source_bucket, "Key": source_key}
        params = {
            "CopySource": copy_source,
            "Bucket": dest_bucket,
            "Key": dest_key,
            "MetadataDirective": metadata_directive
        }
        if metadata and metadata_directive == "REPLACE":
            params["Metadata"] = metadata
        return self.s3.copy_object(**params)
    
    def put_bucket_versioning(self, bucket_name, status):
        return self.s3.put_bucket_versioning(
            Bucket=bucket_name,
            VersioningConfiguration={"Status": status}
        )
    
    def get_bucket_versioning(self, bucket_name):
        return self.s3.get_bucket_versioning(Bucket=bucket_name)
    
    def list_object_versions(self, bucket_name, prefix=None):
        params = {"Bucket": bucket_name}
        if prefix:
            params["Prefix"] = prefix
        return self.s3.list_object_versions(**params)
    
    def put_public_access_block(self, bucket_name, block_public_acls=True, ignore_public_acls=True, 
                               block_public_policy=True, restrict_public_buckets=True):
        return self.s3.put_public_access_block(
            Bucket=bucket_name,
            PublicAccessBlockConfiguration={
                "BlockPublicAcls": block_public_acls,
                "IgnorePublicAcls": ignore_public_acls,
                "BlockPublicPolicy": block_public_policy,
                "RestrictPublicBuckets": restrict_public_buckets
            }
        )
    
    def get_public_access_block(self, bucket_name):
        return self.s3.get_public_access_block(Bucket=bucket_name)
    
    def put_bucket_policy(self, bucket_name, policy):
        return self.s3.put_bucket_policy(Bucket=bucket_name, Policy=policy)
    
    def get_bucket_policy(self, bucket_name):
        return self.s3.get_bucket_policy(Bucket=bucket_name)
    
    def put_bucket_cors(self, bucket_name, cors_configuration):
        return self.s3.put_bucket_cors(Bucket=bucket_name, CORSConfiguration=cors_configuration)
    
    def get_bucket_cors(self, bucket_name):
        return self.s3.get_bucket_cors(Bucket=bucket_name)
    
    def put_bucket_logging(self, bucket_name, target_bucket, target_prefix="logs/"):
        return self.s3.put_bucket_logging(
            Bucket=bucket_name,
            BucketLoggingStatus={
                "LoggingEnabled": {
                    "TargetBucket": target_bucket,
                    "TargetPrefix": target_prefix
                }
            }
        )
    
    def get_bucket_logging(self, bucket_name):
        return self.s3.get_bucket_logging(Bucket=bucket_name)
    
    def put_object_tagging(self, bucket_name, key, tags):
        tag_set = [{"Key": k, "Value": v} for k, v in tags.items()]
        return self.s3.put_object_tagging(
            Bucket=bucket_name,
            Key=key,
            Tagging={"TagSet": tag_set}
        )
    
    def get_object_tagging(self, bucket_name, key):
        return self.s3.get_object_tagging(Bucket=bucket_name, Key=key)
    
    def delete_object_tagging(self, bucket_name, key):
        return self.s3.delete_object_tagging(Bucket=bucket_name, Key=key)
    
    def put_bucket_tagging(self, bucket_name, tags):
        tag_set = [{"Key": k, "Value": v} for k, v in tags.items()]
        return self.s3.put_bucket_tagging(
            Bucket=bucket_name,
            Tagging={"TagSet": tag_set}
        )
    
    def get_bucket_tagging(self, bucket_name):
        return self.s3.get_bucket_tagging(Bucket=bucket_name)
    
    def put_bucket_encryption(self, bucket_name, sse_algorithm="AES256"):
        return self.s3.put_bucket_encryption(
            Bucket=bucket_name,
            ServerSideEncryptionConfiguration={
                "Rules": [{
                    "ApplyServerSideEncryptionByDefault": {
                        "SSEAlgorithm": sse_algorithm
                    }
                }]
            }
        )
    
    def get_bucket_encryption(self, bucket_name):
        return self.s3.get_bucket_encryption(Bucket=bucket_name)
    
    def put_bucket_website(self, bucket_name, index_document, error_document=None):
        config = {"IndexDocument": {"Suffix": index_document}}
        if error_document:
            config["ErrorDocument"] = {"Key": error_document}
        return self.s3.put_bucket_website(Bucket=bucket_name, WebsiteConfiguration=config)
    
    def get_bucket_website(self, bucket_name):
        return self.s3.get_bucket_website(Bucket=bucket_name)
    
    def delete_bucket_website(self, bucket_name):
        return self.s3.delete_bucket_website(Bucket=bucket_name)
    
    def put_bucket_lifecycle_configuration(self, bucket_name, rules):
        return self.s3.put_bucket_lifecycle_configuration(
            Bucket=bucket_name,
            LifecycleConfiguration={"Rules": rules}
        )
    
    def get_bucket_lifecycle_configuration(self, bucket_name):
        return self.s3.get_bucket_lifecycle_configuration(Bucket=bucket_name)
    
    def delete_bucket_lifecycle(self, bucket_name):
        return self.s3.delete_bucket_lifecycle(Bucket=bucket_name)
    
    def put_bucket_ownership_controls(self, bucket_name, object_ownership):
        return self.s3.put_bucket_ownership_controls(
            Bucket=bucket_name,
            OwnershipControls={
                "Rules": [{"ObjectOwnership": object_ownership}]
            }
        )
    
    def get_bucket_ownership_controls(self, bucket_name):
        return self.s3.get_bucket_ownership_controls(Bucket=bucket_name)
    
    def create_multipart_upload(self, bucket_name, key, **kwargs):
        return self.s3.create_multipart_upload(Bucket=bucket_name, Key=key, **kwargs)
    
    def upload_part(self, bucket_name, key, upload_id, part_number, body):
        return self.s3.upload_part(
            Bucket=bucket_name,
            Key=key,
            UploadId=upload_id,
            PartNumber=part_number,
            Body=body
        )
    
    def list_parts(self, bucket_name, key, upload_id):
        return self.s3.list_parts(Bucket=bucket_name, Key=key, UploadId=upload_id)
    
    def complete_multipart_upload(self, bucket_name, key, upload_id, parts):
        return self.s3.complete_multipart_upload(
            Bucket=bucket_name,
            Key=key,
            UploadId=upload_id,
            MultipartUpload={"Parts": parts}
        )
    
    def abort_multipart_upload(self, bucket_name, key, upload_id):
        return self.s3.abort_multipart_upload(
            Bucket=bucket_name,
            Key=key,
            UploadId=upload_id
        )
    
    def list_multipart_uploads(self, bucket_name):
        return self.s3.list_multipart_uploads(Bucket=bucket_name)
    
    def generate_presigned_url(self, method, bucket_name, key, expires_in=3600):
        return self.s3.generate_presigned_url(
            method,
            Params={"Bucket": bucket_name, "Key": key},
            ExpiresIn=expires_in
        )
    
    def calculate_md5(self, data):
        if isinstance(data, str):
            data = data.encode()
        return hashlib.md5(data).hexdigest()
    
    def calculate_sha256(self, data):
        if isinstance(data, str):
            data = data.encode()
        return hashlib.sha256(data).hexdigest()
    
    def random_name(self):
        return "test-" + str(uuid.uuid4())
    
    # Raw API methods for direct REST testing
    def _sign_request(self, method, url, headers, payload):
        """AWS Signature Version 4 signing"""
        parsed_url = requests.utils.urlparse(url)
        host = parsed_url.netloc
        uri = parsed_url.path
        query = parsed_url.query
        
        t = datetime.utcnow()
        amz_date = t.strftime('%Y%m%dT%H%M%SZ')
        date_stamp = t.strftime('%Y%m%d')
        
        headers['host'] = host
        headers['x-amz-date'] = amz_date
        headers['x-amz-content-sha256'] = hashlib.sha256(payload).hexdigest()
        
        # Create canonical request
        canonical_headers = '\n'.join([f"{k.lower()}:{v}" for k, v in sorted(headers.items())]) + '\n'
        signed_headers = ';'.join(sorted([k.lower() for k in headers.keys()]))
        canonical_request = f"{method}\n{uri}\n{query}\n{canonical_headers}\n{signed_headers}\n{headers['x-amz-content-sha256']}"
        
        # Create string to sign
        algorithm = 'AWS4-HMAC-SHA256'
        credential_scope = f"{date_stamp}/{self.region}/s3/aws4_request"
        string_to_sign = f"{algorithm}\n{amz_date}\n{credential_scope}\n{hashlib.sha256(canonical_request.encode()).hexdigest()}"
        
        # Calculate signature
        signing_key = self._get_signature_key(self.aws_secret_access_key, date_stamp, self.region, "s3")
        signature = hmac.new(signing_key, string_to_sign.encode(), hashlib.sha256).hexdigest()
        
        # Add authorization header
        authorization_header = f"{algorithm} Credential={self.aws_access_key_id}/{credential_scope}, SignedHeaders={signed_headers}, Signature={signature}"
        headers['Authorization'] = authorization_header
        
        return headers
    
    def _get_signature_key(self, key, date_stamp, region_name, service_name):
        """Get the signing key for AWS Signature Version 4"""
        k_date = hmac.new(('AWS4' + key).encode(), date_stamp.encode(), hashlib.sha256).digest()
        k_region = hmac.new(k_date, region_name.encode(), hashlib.sha256).digest()
        k_service = hmac.new(k_region, service_name.encode(), hashlib.sha256).digest()
        k_signing = hmac.new(k_service, b'aws4_request', hashlib.sha256).digest()
        return k_signing
    
    def api_create_bucket(self, bucket_name):
        """Raw API call to create bucket"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/"
        headers = {}
        payload = b''
        
        if self.region != 'us-east-1':
            payload = f'<CreateBucketConfiguration><LocationConstraint>{self.region}</LocationConstraint></CreateBucketConfiguration>'.encode()
            headers['content-type'] = 'application/xml'
        
        headers = self._sign_request('PUT', url, headers, payload)
        response = requests.put(url, headers=headers, data=payload)
        return response
    
    def api_delete_bucket(self, bucket_name):
        """Raw API call to delete bucket"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/"
        headers = {}
        payload = b''
        headers = self._sign_request('DELETE', url, headers, payload)
        response = requests.delete(url, headers=headers)
        return response
    
    def api_list_buckets(self):
        """Raw API call to list buckets"""
        url = f"https://s3.{self.region}.amazonaws.com/"
        headers = {}
        payload = b''
        headers = self._sign_request('GET', url, headers, payload)
        response = requests.get(url, headers=headers)
        return response
    
    def api_put_object(self, bucket_name, key, data):
        """Raw API call to put object"""
        if isinstance(data, str):
            data = data.encode()
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/{quote(key)}"
        headers = {'content-type': 'application/octet-stream'}
        headers = self._sign_request('PUT', url, headers, data)
        response = requests.put(url, headers=headers, data=data)
        return response
    
    def api_get_object(self, bucket_name, key):
        """Raw API call to get object"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/{quote(key)}"
        headers = {}
        payload = b''
        headers = self._sign_request('GET', url, headers, payload)
        response = requests.get(url, headers=headers)
        return response
    
    def api_delete_object(self, bucket_name, key):
        """Raw API call to delete object"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/{quote(key)}"
        headers = {}
        payload = b''
        headers = self._sign_request('DELETE', url, headers, payload)
        response = requests.delete(url, headers=headers)
        return response
    
    def api_head_bucket(self, bucket_name):
        """Raw API call to head bucket"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/"
        headers = {}
        payload = b''
        headers = self._sign_request('HEAD', url, headers, payload)
        response = requests.head(url, headers=headers)
        return response
    
    def api_head_object(self, bucket_name, key):
        """Raw API call to head object"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/{quote(key)}"
        headers = {}
        payload = b''
        headers = self._sign_request('HEAD', url, headers, payload)
        response = requests.head(url, headers=headers)
        return response
    
    def api_list_objects(self, bucket_name):
        """Raw API call to list objects"""
        url = f"https://{bucket_name}.s3.{self.region}.amazonaws.com/?list-type=2"
        headers = {}
        payload = b''
        headers = self._sign_request('GET', url, headers, payload)
        response = requests.get(url, headers=headers)
        return response