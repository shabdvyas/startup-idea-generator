#!/usr/bin/env python3
"""Startup Idea Generator - fresh startup ideas with problem, audience and monetisation."""
import argparse, random

PROBLEMS = ["students waste hours organising notes", "small shops lose customers after closing time",
    "parents struggle to track kids' screen time", "freelancers chase late payments",
    "travellers can't find honest local guides", "home cooks throw away leftover food",
    "gym beginners quit in the first month", "local artists can't sell their work online"]
AUDIENCES = ["students", "small business owners", "busy parents", "freelancers", "travellers",
    "home cooks", "fitness beginners", "independent artists"]
SOLUTIONS = ["an AI app that automates it in one tap", "a marketplace that connects both sides",
    "a smart dashboard with weekly insights", "a subscription box that solves it monthly",
    "a community platform with verified reviews"]
MONETISATION = ["freemium with a Pro plan", "a small commission per transaction",
    "monthly subscription", "ads + premium features", "one-time purchase"]

def generate(count=3, seed=None):
    if seed is not None:
        random.seed(seed)
    ideas = []
    for _ in range(count):
        ideas.append({"problem": random.choice(PROBLEMS), "audience": random.choice(AUDIENCES),
                      "solution": random.choice(SOLUTIONS), "money": random.choice(MONETISATION)})
    return ideas

def main():
    p = argparse.ArgumentParser(description="Generate startup ideas.")
    p.add_argument("--count", type=int, default=3)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    print("Startup Idea Generator\n" + "-" * 45)
    for i, idea in enumerate(generate(args.count, args.seed), 1):
        print(f"{i}. Problem: {idea['problem'].capitalize()} ({idea['audience']}).")
        print(f"   Solution: {idea['solution'].capitalize()}.")
        print(f"   Make money: {idea['money']}.\n")

if __name__ == "__main__":
    main()
