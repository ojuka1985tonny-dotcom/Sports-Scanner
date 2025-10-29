import time, random

class MockFetcher:
    def fetch_odds(self):
        return [
            {"match_id":"M1","home_team":"Alpha","away_team":"Beta","market":"1X2",
             "odds":{"Home":2.10 + random.uniform(-0.05,0.05),
                     "Draw":3.40 + random.uniform(-0.05,0.05),
                     "Away":3.20 + random.uniform(-0.05,0.05)},
             "timestamp": time.time()}
        ]
