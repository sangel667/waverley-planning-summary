applications = [
    {"reference": "WA/2026/1001", "status": "Approved"},
    {"reference": "WA/2026/1002", "status": "Pending"},
    {"reference": "WA/2026/1003", "status": "Refused"},
    {"reference": "WA/2026/1004", "status": "Approved"}
]

print("Waverley Planning Application Summary")
print("-------------------------------------")

for app in applications:
    print(f"{app['reference']} - {app['status']}")

print("-------------------------------------")
print(f"Total applications: {len(applications)}")
