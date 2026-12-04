import math

def wasted(true_chances, planned_chances):
    # true_chances: how often each outcome really happens
    # planned_chances: the chances you set your questions up for
    # return the extra yes/no questions per outcome, on average
    needed_questions = [math.log2(1/p) for p in true_chances]
    asked_questions = [math.log2(1/p) for p in planned_chances]
    wasted_questions = [a-n for n,a in zip(needed_questions,asked_questions)]
    extra_cost = sum([t*w for t,w in zip(true_chances, wasted_questions)])

    return extra_cost