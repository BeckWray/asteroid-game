from constants import SMALL_ASTEROID_SCORE, MEDIUM_ASTEROID_SCORE, LARGE_ASTEROID_SCORE, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS

class Score():
    def __init__(self):
        self.total_score = 0


    def add_score(self, radius):
        if radius <= ASTEROID_MIN_RADIUS:
            self.total_score += SMALL_ASTEROID_SCORE
        elif radius >= ASTEROID_MAX_RADIUS:
            self.total_score += LARGE_ASTEROID_SCORE
        else:
            self.total_score += MEDIUM_ASTEROID_SCORE
