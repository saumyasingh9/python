import Boto3
s3 = Boto3.client("s3")
def show_buckets(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)

show_buckets(s3)