"""
Daily Mood Tracker & Mental Wellness Analyzer
Author: Ananya Pandey
GitHub: github.com/annya2412
"""

import json
import os
from datetime import datetime, date
from collections import Counter


DATA_FILE = "mood_data.json"

MOODS = {
    "1": ("😄", "Happy"),
    "2": ("😌", "Calm"),
    "3": ("😐", "Neutral"),
    "4": ("😔", "Sad"),
    "5": ("😤", "Stressed"),
    "6": ("😴", "Tired"),
    "7": ("🤩", "Excited"),
    "8": ("😰", "Anxious"),
}

TIPS = {
    "Happy":   "Keep the energy going! Share your positivity with someone today. 🌟",
    "Calm":    "You're in a great headspace. Perfect time to focus on deep work. 🧘",
    "Neutral": "Nothing wrong with steady. Try something small that brings you joy. 🎵",
    "Sad":     "It's okay to feel this way. Talk to a friend or take a short walk. 🤗",
    "Stressed":"Take 5 deep breaths. Break your tasks into smaller steps. 💪",
    "Tired":   "Rest is productive! Even a 20-minute nap can reset your brain. 😴",
    "Excited": "Channel that energy into something creative or productive! 🚀",
    "Anxious": "Ground yourself: name 5 things you can see around you right now. 🌿",
}


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_data(entries):
    with open(DATA_FILE, "w") as f:
        json.dump(entries, f, indent=2)


def log_mood():
    print("\n── How are you feeling today? ──")
    for key, (emoji, label) in MOODS.items():
        print(f"  {key}. {emoji}  {label}")

    choice = input("\nEnter number: ").strip()
    if choice not in MOODS:
        print("Invalid choice. Try again.")
        return

    emoji, mood_name = MOODS[choice]
    note = input("Add a quick note (or press Enter to skip): ").strip()
    energy = input("Energy level? (1 = low, 5 = high): ").strip()

    entry = {
        "date": str(date.today()),
        "time": datetime.now().strftime("%H:%M"),
        "mood": mood_name,
        "emoji": emoji,
        "note": note,
        "energy": energy if energy in ["1","2","3","4","5"] else "N/A"
    }

    entries = load_data()
    entries.append(entry)
    save_data(entries)

    print(f"\n✅ Logged! You're feeling {emoji} {mood_name}")
    print(f"💡 Tip: {TIPS[mood_name]}")


def view_history():
    entries = load_data()
    if not entries:
        print("\nNo entries yet. Start logging your mood!")
        return

    print(f"\n── Your Mood History ({len(entries)} entries) ──")
    for e in entries[-10:][::-1]:
        print(f"  {e['date']} {e['time']}  {e['emoji']} {e['mood']}"
              + (f"  — {e['note']}" if e['note'] else "")
              + f"  [Energy: {e['energy']}]")


def show_insights():
    entries = load_data()
    if len(entries) < 3:
        print("\nLog at least 3 entries to see insights!")
        return

    moods = [e["mood"] for e in entries]
    mood_counts = Counter(moods)
    most_common = mood_counts.most_common(1)[0]

    print("\n── Your Wellness Insights ──")
    print(f"  Total entries logged : {len(entries)}")
    print(f"  Most frequent mood   : {most_common[0]} ({most_common[1]} times)")

    print("\n  Mood breakdown:")
    for mood, count in mood_counts.most_common():
        bar = "█" * count
        emoji = next(e for _, (e, m) in MOODS.items() if m == mood)
        print(f"    {emoji} {mood:<10} {bar} ({count})")

    last7 = [e for e in entries if e["date"] >= str(date.today().replace(day=max(1, date.today().day - 7)))]
    positive = sum(1 for e in last7 if e["mood"] in ["Happy", "Calm", "Excited"])
    if last7:
        score = round((positive / len(last7)) * 100)
        print(f"\n  Wellness score (last 7 days): {score}% positive 🌈")


def main():
    print("╔══════════════════════════════════╗")
    print("║   Daily Mood Tracker 🌸           ║")
    print("║   by Ananya Pandey                ║")
    print("╚══════════════════════════════════╝")

    while True:
        print("\n  1. Log today's mood")
        print("  2. View history")
        print("  3. See insights")
        print("  4. Exit")

        choice = input("\n→ ").strip()
        if choice == "1":
            log_mood()
        elif choice == "2":
            view_history()
        elif choice == "3":
            show_insights()
        elif choice == "4":
            print("\nTake care of yourself! 💜\n")
            break
        else:
            print("Please enter 1–4.")


if __name__ == "__main__":
    main()
