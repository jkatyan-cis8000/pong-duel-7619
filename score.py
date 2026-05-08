class Score:
    WINNING_SCORE = 5

    def __init__(self):
        self.player1_score = 0
        self.player2_score = 0

    def increment(self, player):
        if player == 1:
            self.player1_score += 1
        elif player == 2:
            self.player2_score += 1

    def check_winner(self):
        if self.player1_score >= self.WINNING_SCORE:
            return 1
        elif self.player2_score >= self.WINNING_SCORE:
            return 2
        return None

    def reset(self):
        self.player1_score = 0
        self.player2_score = 0

    def get_scores(self):
        return (self.player1_score, self.player2_score)
