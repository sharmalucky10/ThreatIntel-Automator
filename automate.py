import requests


API_KEY = "USE YOUR OWN API KEY HERE "
IP_ADDRESS = input("Paste the IP address to check: ")
url = f"https://www.virustotal.com/api/v3/ip_addresses/{IP_ADDRESS}"

headers = {
    "x-apikey": API_KEY
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    stats = data['data']['attributes']['last_analysis_stats']
    
    print(f"--- Analysis Report for {IP_ADDRESS} ---")
    print(f"Malicious Count: {stats['malicious']}") 
    print(f"Undetected Count: {stats['undetected']}")
    print(f"Harmless Count: {stats['harmless']}")
else:
    # Here I handle Error code IF network is not working
    print(f"Error: Status Code {response.status_code}")