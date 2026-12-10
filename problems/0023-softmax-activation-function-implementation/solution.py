import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    if not scores:
        return []

    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]