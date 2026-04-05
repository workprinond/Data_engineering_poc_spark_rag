import pandas as pd
import random
from datetime import datetime, timedelta

countries = ['Germany', 'France', 'Spain', 'Italy', 'Netherlands']
violations = ['Art. 5 Data minimization', 'Art. 6 Lawful processing', 
              'Art. 17 Right to erasure', 'Art. 32 Security',
              'Art. 33 Breach notification', 'Art. 35 DPIA']
companies = ['TechCorp', 'DataStore', 'CloudSystems', 'AdTech GmbH', 'Ecommerce BV']

data = []
for i in range(500):  # 500 cases for faster processing
    # Realistic fines: most under €1M
    if random.random() < 0.05:
        fine = random.randint(20_000_000, 50_000_000)
    elif random.random() < 0.15:
        fine = random.randint(1_000_000, 20_000_000)
    else:
        fine = random.randint(10_000, 1_000_000)
    
    data.append({
        'case_id': f'GDPR-2024-{i:04d}',
        'country': random.choice(countries),
        'company': random.choice(companies),
        'fine_amount': fine,
        'decision_date': (datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d'),
        'violation_type': random.choice(violations),
        'text_content': f"Violation of {random.choice(violations)}. Fine: €{fine:,}.",
        'summary': f"{random.choice(violations)} case"
    })

df = pd.DataFrame(data)
df.to_csv('data/gdpr_cases.csv', index=False)
print(f"✅ Generated {len(df)} GDPR cases")
print(f"   Total fines: €{df['fine_amount'].sum():,.0f}")
print(f"   Avg fine: €{df['fine_amount'].mean():,.0f}")
