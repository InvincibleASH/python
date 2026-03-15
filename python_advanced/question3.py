import boto3
from datetime import datetime, timedelta

ce = boto3.client('ce')

end = datetime.today().strftime('%Y-%m-%d')
start = (datetime.today() - timedelta(days=30)).strftime('%Y-%m-%d')

response = ce.get_cost_and_usage(
    TimePeriod={
        'Start': start,
        'End': end
    },
    Granularity='MONTHLY',
    Metrics=['UnblendedCost'],
    GroupBy=[
        {
            'Type': 'DIMENSION',
            'Key': 'REGION'
        }
    ]
)

regions_with_cost = set()

for group in response['ResultsByTime'][0]['Groups']:
    region = group['Keys'][0]
    cost = float(group['Metrics']['UnblendedCost']['Amount'])

    if cost > 0:
        regions_with_cost.add(region)

print("Regions with billed resources:\n")

for r in sorted(regions_with_cost):
    print(r)