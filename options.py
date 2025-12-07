# This file contains the options that you should modify to solve Question 2

def question2_1():
    #TODO: Choose options that would lead to the desired results 
    return {
        # Prefer the near +1 via short, dangerous path: low noise, low discount so near reward dominates
        "noise": 0.0,
        "discount_factor": 0.2,
        "living_reward": 0.0
    }

def question2_2():
    #TODO: Choose options that would lead to the desired results
    return {
        # Prefer the near +1 via the long, safe path: higher noise to avoid edges, moderate discount
        "noise": 0.2,
        "discount_factor": 0.3,
        "living_reward": 0.0
    }

def question2_3():
    #TODO: Choose options that would lead to the desired results
    return {
        # Prefer the far +10 via short, dangerous path: high discount for long-term + low noise
        "noise": 0.0,
        "discount_factor": 0.9,
        "living_reward": 0.0
    }

def question2_4():
    #TODO: Choose options that would lead to the desired results
    return {
        # Prefer the far +10 via long, safe path: high discount, moderate noise, slight negative living reward to prefer shorter paths
        "noise": 0.2,
        "discount_factor": 1.0,
        "living_reward": -0.1
    }

def question2_5():
    #TODO: Choose options that would lead to the desired results
    return {
        # Avoid terminals and keep going: larger positive living reward to greatly prefer continuing
        "noise": 0.0,
        "discount_factor": 1.0,
        "living_reward": 2.0
    }

def question2_6():
    #TODO: Choose options that would lead to the desired results
    return {
        # Seek any terminal ASAP (even -10): deterministic with slight negative living reward
        "noise": 0.0,
        "discount_factor": 1.0,
        "living_reward": -0.5
    }