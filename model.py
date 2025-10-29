from scipy.stats import poisson

class Elo:
    def __init__(self, k=20, base=1500):
        self.k = k
        self.ratings = {}
        self.base = base
    def rating(self, team):
        return self.ratings.get(team, self.base)

def poisson_1x2_prob(elo, home, away):
    diff = (elo.rating(home) - elo.rating(away)) / 400.0
    lambda_home = max(0.2, min(3.5, 1.35 * (1 + diff + 0.1)))
    lambda_away = max(0.1, min(3.0, 1.10 * (1 - diff)))
    probs = {"Home":0.0, "Draw":0.0, "Away":0.0}
    for gh in range(7):
        for ga in range(7):
            p = poisson.pmf(gh, lambda_home) * poisson.pmf(ga, lambda_away)
            if gh > ga:
                probs["Home"] += p
            elif gh == ga:
                probs["Draw"] += p
            else:
                probs["Away"] += p
    s = sum(probs.values())
    for k in probs:
        probs[k] = probs[k]/s
    return probs
