from model import poisson_1x2_prob

def ev_per_unit(p, odds):
    return (p * (odds - 1)) - (1 - p)

class Scanner:
    def __init__(self, fetcher, elo):
        self.fetcher = fetcher
        self.elo = elo

    def scan_once(self):
        markets = self.fetcher.fetch_odds()
        opportunities = []
        for m in markets:
            probs = poisson_1x2_prob(self.elo, m["home_team"], m["away_team"])
            for outcome, odds in m["odds"].items():
                model_p = probs.get(outcome, 0.0)
                ev = ev_per_unit(model_p, odds)
                if ev > 0:
                    opportunities.append({
                        "teams": f"{m['home_team']} vs {m['away_team']}",
                        "outcome": outcome,
                        "odds": odds,
                        "model_p": model_p,
                        "ev_per_unit": ev
                    })
        return opportunities
