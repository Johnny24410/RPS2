import random

counter_move = {"R": "P", "P": "S", "S": "R"}

def player(prev_play, opponent_history=[]):

    if not hasattr(player, "history"):
        player.history = []
        player.markov = {}

    if prev_play:
        player.history.append(prev_play)

    hist = player.history
    markov = player.markov

    n = 3

    # -----------------------
    # IMPROVED EARLY GAME
    # -----------------------
    if len(hist) < 4:
        return "R"

    # -----------------------
    # UPDATE MARKOV
    # -----------------------
    if len(hist) > n:
        key = "".join(hist[-(n+1):-1])
        nxt = hist[-1]

        if key not in markov:
            markov[key] = {"R": 0, "P": 0, "S": 0}

        markov[key][nxt] += 1

    # -----------------------
    # STRONG PREDICTION LOGIC
    # -----------------------
    pattern = "".join(hist[-n:])

    if pattern in markov:
        prediction = max(markov[pattern], key=markov[pattern].get)
    else:
        # fallback: frequency-based prediction (BETTER than random)
        freq = {"R": 0, "P": 0, "S": 0}
        for move in hist[-10:]:
            freq[move] += 1
        prediction = max(freq, key=freq.get)

    # -----------------------
    # FINAL COUNTER MOVE
    # -----------------------
    return counter_move[prediction]


def reset():
    if hasattr(player, "history"):
        player.history = []
        player.markov = {}