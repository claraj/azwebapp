import requests 

resp = requests.get('https://prices.azure.com/api/retail/prices').json()
items = resp['Items']
regions = { i['armRegionName'] for i in items }
regions = [ r for r in regions if r and not ' ' in r ]
print(regions)