import boto3
import csv

ec2 = boto3.client('ec2')

regions = [region['RegionName'] for region in ec2.describe_regions()['Regions']]

data = []

for region in regions:
    regional_client = boto3.client('ec2', region_name=region)

    paginator = regional_client.get_paginator('describe_instance_type_offerings')

    instance_types = set()

    for page in paginator.paginate(LocationType='region'):
        for itype in page['InstanceTypeOfferings']:
            instance_types.add(itype['InstanceType'])

    for instance in instance_types:
        data.append([region, instance])

with open('ec2_instance_types_by_region.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['Region', 'instance_type'])
    writer.writerows(data)

print("CSV file created: ec2_instance_types_by_region.csv")