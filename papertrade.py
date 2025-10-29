class PaperTrader:
    def __init__(self, bankroll=1000):
        self.bankroll = bankroll
        self.ledger = []

    def place(self, opp):
        stake = max(1.0, 0.02 * self.bankroll)
        self.ledger.append({
            "teams": opp["teams"],
            "outcome": opp["outcome"],
            "odds": opp["odds"],
            "stake": round(stake,2)
        })
        return stake
