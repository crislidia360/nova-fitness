"""
NOVA Fitness — Instagram Caption Generator
Generates Instagram captions from templates for different content pillars.
Usage: python generate-captions.py --pillar "Workout Tips" --topic "squat form"
       python generate-captions.py --batch 7  (generates 7 days of mixed captions)
"""

import argparse
import json
import random
from datetime import datetime, timedelta

# Caption templates organized by content pillar
TEMPLATES = {
    "Workout Tips": [
        "Here's a {topic} tip that changed everything for me:\n\n{tip}\n\nSave this for your next workout.\n\n{cta}\n\n{hashtags}",
        "Stop doing {topic} wrong.\n\nMost people make this mistake:\n{mistake}\n\nHere's what to do instead:\n{fix}\n\n{cta}\n\n{hashtags}",
        "3 ways to improve your {topic} today:\n\n1. {point_1}\n2. {point_2}\n3. {point_3}\n\nWhich one are you trying first? Drop a comment!\n\n{cta}\n\n{hashtags}",
    ],
    "Nutrition": [
        "What I eat in a day (simple & balanced):\n\nBreakfast: {meal_1}\nLunch: {meal_2}\nDinner: {meal_3}\nSnack: {snack}\n\nNo fancy ingredients. No restriction. Just real food.\n\n{cta}\n\n{hashtags}",
        "The truth about {topic}:\n\n{truth}\n\nStop overcomplicating nutrition.\n\n{cta}\n\n{hashtags}",
        "{topic} myth vs. reality:\n\nMyth: {myth}\nReality: {reality}\n\nKnowledge is power.\n\n{cta}\n\n{hashtags}",
    ],
    "Motivation": [
        "Reminder: {reminder}\n\nYou don't need to be perfect. You need to be consistent.\n\nDouble tap if you needed this today.\n\n{cta}\n\n{hashtags}",
        "Day 1 or Day 100 — what matters is that you showed up.\n\n{message}\n\nTag someone who needs to hear this.\n\n{cta}\n\n{hashtags}",
        "The difference between where you are and where you want to be?\n\n{answer}\n\nLet's go.\n\n{cta}\n\n{hashtags}",
    ],
    "Product Promo": [
        "Tired of guessing what workout to do?\n\nThe {product_name} has {product_feature}.\n\nLink in bio to grab yours.\n\n{cta}\n\n{hashtags}",
        "New week, new goals. Start with a plan.\n\n{product_name} gives you:\n- {benefit_1}\n- {benefit_2}\n- {benefit_3}\n\nLink in bio.\n\n{cta}\n\n{hashtags}",
    ],
    "Education": [
        "Did you know?\n\n{fact}\n\nThe more you know, the better you train.\n\nSave this for later!\n\n{cta}\n\n{hashtags}",
        "Let's talk about {topic}.\n\n{explanation}\n\nQuestions? Drop them in the comments.\n\n{cta}\n\n{hashtags}",
    ],
}

# Hashtag pools by category
HASHTAG_POOLS = {
    "Workout Tips": [
        "#homeworkout", "#workoutmotivation", "#fitnessgirl", "#bodyweightworkout",
        "#workoutathome", "#exercisetips", "#fitnesstips", "#workoutroutine",
        "#strengthtraining", "#tonedarms", "#gluteworkout", "#coreworkout",
        "#noequipmentworkout", "#fitlife", "#trainhard", "#workoutinspo",
        "#fitnessjourney", "#healthylifestyle", "#getfit", "#strongwomen",
        "#fitfam", "#workoutideas", "#exerciseathome", "#functionalfitness"
    ],
    "Nutrition": [
        "#mealprep", "#healthyeating", "#nutritiontips", "#cleaneating",
        "#healthyrecipes", "#mealprepping", "#macros", "#healthyfood",
        "#eatclean", "#mealprepideas", "#healthylifestyle", "#nutrition",
        "#foodprep", "#healthymeals", "#balanceddiet", "#wholefoods",
        "#mealprepmonday", "#healthyliving", "#fitfood", "#foodismedicine"
    ],
    "Motivation": [
        "#fitnessmotivation", "#gymlife", "#nevergiveup", "#mindset",
        "#motivationmonday", "#believeinyourself", "#strongnotskinny",
        "#fitspiration", "#goals", "#consistency", "#positivevibes",
        "#selflove", "#healthymindset", "#wellnessjourney", "#empowerment",
        "#strongwomen", "#fitnessgoals", "#keepgoing", "#grind", "#dedication"
    ],
    "Product Promo": [
        "#fitnessguide", "#workoutplan", "#digitalproduct", "#fitnessebook",
        "#trainingplan", "#mealplan", "#fitnessprogram", "#onlinecoach",
        "#aicoach", "#virtualcoach", "#fitnesstransformation", "#getstarted",
        "#investinyourself", "#healthyhabits", "#newbeginnings", "#levelup",
        "#fitnesscommunity", "#workoutguide", "#exerciseplan", "#transformyourbody"
    ],
    "Education": [
        "#fitnesstips", "#didyouknow", "#fitnesseducation", "#learnmore",
        "#exercisescience", "#fitfacts", "#healthtips", "#wellnesstips",
        "#bodyscience", "#trainsmart", "#knowledgeispower", "#healthfacts",
        "#fitnessknowledge", "#sciencebacked", "#educate", "#fitnessfacts",
        "#wellnesseducation", "#exercisetips", "#healthyliving", "#smarttraining"
    ]
}

# Post times optimized for engagement
POST_TIMES = ["7:00 AM EST", "8:30 AM EST", "12:00 PM EST", "12:30 PM EST",
              "5:00 PM EST", "6:00 PM EST", "7:30 PM EST", "8:00 PM EST"]

# CTAs rotation
CTAS = [
    "Follow @novafitness for daily workout tips!",
    "Link in bio for your free starter guide!",
    "Save this post for your next workout!",
    "Share with a friend who needs this!",
    "Comment your favorite move below!",
    "Tap the link in bio to get NOVA's programs!",
    "Double tap if you agree!",
    "Follow for more science-based fitness content!",
]

# AI coach disclosure (include periodically)
AI_DISCLOSURE = "\n\n[AI Coach] NOVA is a virtual AI-generated fitness coach. Content is for informational purposes only."


def get_hashtags(pillar, count=20):
    """Get randomized hashtags for a pillar."""
    pool = HASHTAG_POOLS.get(pillar, HASHTAG_POOLS["Workout Tips"])
    return " ".join(random.sample(pool, min(count, len(pool))))


def generate_caption(pillar, topic="fitness"):
    """Generate a single caption for a given pillar."""
    templates = TEMPLATES.get(pillar, TEMPLATES["Workout Tips"])
    template = random.choice(templates)
    hashtags = get_hashtags(pillar)
    cta = random.choice(CTAS)

    # Fill in template with placeholder content
    caption = template.format(
        topic=topic,
        tip=f"Focus on form before speed. Quality reps build real strength.",
        mistake=f"Rushing through reps without controlling the movement.",
        fix=f"Slow down. 2 seconds up, 2 seconds down. Feel every rep.",
        point_1="Focus on full range of motion",
        point_2="Control the eccentric (lowering) phase",
        point_3="Breathe — exhale on effort, inhale on release",
        meal_1="Overnight oats with berries and protein",
        meal_2="Chicken quinoa bowl with roasted veggies",
        meal_3="Salmon with sweet potato and greens",
        snack="Greek yogurt with almonds",
        truth=f"There's no single 'best' diet. Consistency and balance win every time.",
        myth=f"Carbs make you gain weight.",
        reality=f"Carbs are your body's preferred energy source. Choose whole grains and fruits.",
        reminder=f"Progress isn't linear. Bad days don't erase good weeks.",
        message=f"Your only competition is the person you were yesterday.",
        answer=f"One more rep. One more day. One more decision to show up for yourself.",
        fact=f"Muscle doesn't turn into fat. They're completely different tissues.",
        explanation=f"Understanding this concept will help you train smarter and see better results.",
        product_name="Home Workout Bible",
        product_feature="50 exercises and 12 complete routines — zero equipment needed",
        benefit_1="Step-by-step exercise descriptions",
        benefit_2="12 ready-to-go routines for every goal",
        benefit_3="Monthly training calendar",
        hashtags=hashtags,
        cta=cta
    )

    return caption


def generate_batch(days, start_date=None):
    """Generate a batch of captions for multiple days."""
    if start_date is None:
        start_date = datetime.now() + timedelta(days=1)

    pillars = list(TEMPLATES.keys())
    results = []

    for i in range(days):
        date = start_date + timedelta(days=i)
        pillar = pillars[i % len(pillars)]
        caption = generate_caption(pillar)

        # Add AI disclosure every 5th post
        if (i + 1) % 5 == 0:
            caption += AI_DISCLOSURE

        results.append({
            "day": i + 1,
            "date": date.strftime("%Y-%m-%d"),
            "pillar": pillar,
            "post_time": random.choice(POST_TIMES),
            "caption": caption
        })

    return results


def main():
    parser = argparse.ArgumentParser(description="Generate NOVA Fitness Instagram captions")
    parser.add_argument("--pillar", choices=list(TEMPLATES.keys()),
                        help="Content pillar for single caption")
    parser.add_argument("--topic", default="fitness", help="Topic for the caption")
    parser.add_argument("--batch", type=int, help="Generate N days of captions")
    parser.add_argument("--output", help="Output JSON file path")
    args = parser.parse_args()

    if args.batch:
        results = generate_batch(args.batch)
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            print(f"Generated {args.batch} captions saved to {args.output}")
        else:
            for r in results:
                print(f"\n--- Day {r['day']} ({r['date']}) | {r['pillar']} | {r['post_time']} ---")
                print(r['caption'][:200] + "...")
    elif args.pillar:
        caption = generate_caption(args.pillar, args.topic)
        print(caption)
    else:
        print("Use --batch N to generate N days of captions, or --pillar to generate one.")
        print("Example: python generate-captions.py --batch 7 --output weekly-captions.json")


if __name__ == "__main__":
    main()
