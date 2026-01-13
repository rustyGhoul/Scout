import requests
from pytrends.request import TrendReq

# 1. Setup Google Trends
pytrends = TrendReq(hl='en-US', tz=360)

def get_opportunity_score(keyword):
    # Get google Trends data (Demand)
    pytrends.build_payload([keyword], timeframe='today 12-m')
    demand_df = pytrends.interest_over_time()
    avg_demand = demand_df[keyword].mean() if not demand_df.empty else 0

    # Get Etsy listing count (Competition)
    # Using Etsy v3 API (Requires API Key)
    url = url = f"https://openapi.etsy.com/v3/application/listings/active?keywords={keyword}"
    headers = {"x-api-key": "etsy api key"}
    response = requests.get(url, headers=headers).json()
    competition_count = response.get('count', 0)
    
    # Opportunity Score = Demand / (Competition + 1)
    # Highre is better!
    score = avg_demand / (comptition_count + 1) * 1000
    return score

# Example Check
keywords = ["Cyberpunk Poster", "Hard Sci-Fi Blueprint", "MCRN Fan Art"]
for kw in keywords:
    print(f"{kw} score: {get_opportunity_score(kw)}")

