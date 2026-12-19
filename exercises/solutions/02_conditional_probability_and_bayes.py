"""Unit 2 exercise: conditional probability and Bayes' rule.

Fill in every function marked TODO, then run:
    python exercises/02_conditional_probability_and_bayes.py
Lesson: lessons/02-conditional-probability-and-bayes.md
"""
import random


def total_probability(prior, p_alert_if_attack, p_alert_if_normal):
    """P(alert) by the law of total probability."""
    # SOLUTION
    return prior * p_alert_if_attack + (1 - prior) * p_alert_if_normal
    # END SOLUTION


def posterior(prior, p_alert_if_attack, p_alert_if_normal):
    """P(attack | alert) by Bayes' rule."""
    # SOLUTION
    return prior * p_alert_if_attack / total_probability(prior, p_alert_if_attack, p_alert_if_normal)
    # END SOLUTION


def two_detectors(prior, sens, fpr):
    """P(attack | two independent detectors both alert). Each detector has the same
    sensitivity and false-positive rate, and they are independent given the truth.
    Hint: the first posterior becomes the second prior."""
    # SOLUTION
    return posterior(posterior(prior, sens, fpr), sens, fpr)
    # END SOLUTION


def simulate_posterior(prior, sens, fpr, n=200_000, seed=0):
    """Estimate P(attack | alert) by simulating n connections."""
    rng = random.Random(seed)
    # SOLUTION
    alerts = attacks_alerted = 0
    for _ in range(n):
        attack = rng.random() < prior
        alert = rng.random() < (sens if attack else fpr)
        if alert:
            alerts += 1
            attacks_alerted += attack
    return attacks_alerted / alerts
    # END SOLUTION


def check():
    assert abs(total_probability(0.001, 0.99, 0.01) - 0.01098) < 1e-6
    p = posterior(0.001, 0.99, 0.01)
    assert abs(p - 0.0902) < 1e-3, p
    assert abs(two_detectors(0.001, 0.99, 0.01) - 0.9075) < 1e-3
    assert abs(simulate_posterior(0.01, 0.99, 0.01) - posterior(0.01, 0.99, 0.01)) < 0.03
    print("All checks passed")


if __name__ == "__main__":
    check()
