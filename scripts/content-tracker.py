"""
NOVA Fitness — Content Tracker
Tracks published content, schedules, and basic metrics.
Stores data in a local JSON file.
Usage:
  python content-tracker.py add --platform instagram --title "Squat Tips" --status published
  python content-tracker.py list --platform instagram
  python content-tracker.py stats
  python content-tracker.py upcoming
"""

import argparse
import json
import os
from datetime import datetime, timedelta

TRACKER_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "tracker.json")


def load_tracker():
    """Load tracker data from JSON file."""
    if os.path.exists(TRACKER_FILE):
        with open(TRACKER_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"entries": [], "last_updated": None}


def save_tracker(data):
    """Save tracker data to JSON file."""
    data["last_updated"] = datetime.now().isoformat()
    os.makedirs(os.path.dirname(TRACKER_FILE), exist_ok=True)
    with open(TRACKER_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def add_entry(platform, title, status="scheduled", content_type="post",
              scheduled_date=None, url=None, notes=None):
    """Add a new content entry to the tracker."""
    data = load_tracker()
    entry = {
        "id": len(data["entries"]) + 1,
        "platform": platform,
        "title": title,
        "content_type": content_type,
        "status": status,
        "scheduled_date": scheduled_date or datetime.now().strftime("%Y-%m-%d"),
        "published_date": datetime.now().strftime("%Y-%m-%d") if status == "published" else None,
        "url": url,
        "notes": notes,
        "metrics": {
            "views": 0,
            "likes": 0,
            "comments": 0,
            "shares": 0,
            "clicks": 0
        },
        "created_at": datetime.now().isoformat()
    }
    data["entries"].append(entry)
    save_tracker(data)
    print(f"Added: [{platform}] {title} (Status: {status})")
    return entry


def update_metrics(entry_id, views=0, likes=0, comments=0, shares=0, clicks=0):
    """Update metrics for a content entry."""
    data = load_tracker()
    for entry in data["entries"]:
        if entry["id"] == entry_id:
            entry["metrics"]["views"] = views
            entry["metrics"]["likes"] = likes
            entry["metrics"]["comments"] = comments
            entry["metrics"]["shares"] = shares
            entry["metrics"]["clicks"] = clicks
            save_tracker(data)
            print(f"Updated metrics for entry #{entry_id}: {entry['title']}")
            return
    print(f"Entry #{entry_id} not found.")


def update_status(entry_id, status):
    """Update status of a content entry."""
    data = load_tracker()
    for entry in data["entries"]:
        if entry["id"] == entry_id:
            entry["status"] = status
            if status == "published":
                entry["published_date"] = datetime.now().strftime("%Y-%m-%d")
            save_tracker(data)
            print(f"Updated status of #{entry_id} to '{status}'")
            return
    print(f"Entry #{entry_id} not found.")


def list_entries(platform=None, status=None):
    """List content entries with optional filtering."""
    data = load_tracker()
    entries = data["entries"]

    if platform:
        entries = [e for e in entries if e["platform"].lower() == platform.lower()]
    if status:
        entries = [e for e in entries if e["status"].lower() == status.lower()]

    if not entries:
        print("No entries found.")
        return

    print(f"\n{'ID':>4} | {'Platform':<12} | {'Status':<10} | {'Date':<12} | {'Title'}")
    print("-" * 80)
    for e in entries:
        date = e.get("published_date") or e.get("scheduled_date", "N/A")
        print(f"{e['id']:>4} | {e['platform']:<12} | {e['status']:<10} | {date:<12} | {e['title'][:40]}")
    print(f"\nTotal: {len(entries)} entries")


def show_stats():
    """Show content publishing statistics."""
    data = load_tracker()
    entries = data["entries"]

    if not entries:
        print("No entries to analyze.")
        return

    # Count by platform
    platforms = {}
    statuses = {}
    for e in entries:
        platforms[e["platform"]] = platforms.get(e["platform"], 0) + 1
        statuses[e["status"]] = statuses.get(e["status"], 0) + 1

    print("\n=== NOVA Content Tracker — Stats ===\n")
    print(f"Total entries: {len(entries)}")
    print(f"Last updated: {data.get('last_updated', 'Never')}\n")

    print("By Platform:")
    for p, count in sorted(platforms.items()):
        print(f"  {p}: {count}")

    print("\nBy Status:")
    for s, count in sorted(statuses.items()):
        print(f"  {s}: {count}")

    # Total metrics
    total_views = sum(e["metrics"]["views"] for e in entries)
    total_likes = sum(e["metrics"]["likes"] for e in entries)
    total_comments = sum(e["metrics"]["comments"] for e in entries)
    total_clicks = sum(e["metrics"]["clicks"] for e in entries)

    print(f"\nTotal Metrics:")
    print(f"  Views: {total_views:,}")
    print(f"  Likes: {total_likes:,}")
    print(f"  Comments: {total_comments:,}")
    print(f"  Link Clicks: {total_clicks:,}")


def show_upcoming(days=7):
    """Show content scheduled for the next N days."""
    data = load_tracker()
    today = datetime.now().date()
    cutoff = today + timedelta(days=days)

    upcoming = []
    for e in data["entries"]:
        if e["status"] == "scheduled" and e.get("scheduled_date"):
            try:
                sched_date = datetime.strptime(e["scheduled_date"], "%Y-%m-%d").date()
                if today <= sched_date <= cutoff:
                    upcoming.append(e)
            except ValueError:
                pass

    if not upcoming:
        print(f"No content scheduled for the next {days} days.")
        return

    print(f"\n=== Upcoming Content (Next {days} Days) ===\n")
    for e in sorted(upcoming, key=lambda x: x["scheduled_date"]):
        print(f"  {e['scheduled_date']} | {e['platform']:<12} | {e['title']}")
    print(f"\n{len(upcoming)} items scheduled.")


def main():
    parser = argparse.ArgumentParser(description="NOVA Fitness Content Tracker")
    subparsers = parser.add_subparsers(dest="command")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a content entry")
    add_parser.add_argument("--platform", required=True,
                           choices=["instagram", "tiktok", "twitter", "blog", "email"])
    add_parser.add_argument("--title", required=True)
    add_parser.add_argument("--status", default="scheduled",
                           choices=["draft", "scheduled", "published", "archived"])
    add_parser.add_argument("--type", default="post",
                           choices=["post", "reel", "carousel", "story", "article", "thread", "email"])
    add_parser.add_argument("--date", help="Scheduled date (YYYY-MM-DD)")
    add_parser.add_argument("--url", help="Published URL")
    add_parser.add_argument("--notes", help="Additional notes")

    # List command
    list_parser = subparsers.add_parser("list", help="List content entries")
    list_parser.add_argument("--platform", help="Filter by platform")
    list_parser.add_argument("--status", help="Filter by status")

    # Metrics command
    metrics_parser = subparsers.add_parser("metrics", help="Update entry metrics")
    metrics_parser.add_argument("--id", type=int, required=True)
    metrics_parser.add_argument("--views", type=int, default=0)
    metrics_parser.add_argument("--likes", type=int, default=0)
    metrics_parser.add_argument("--comments", type=int, default=0)
    metrics_parser.add_argument("--shares", type=int, default=0)
    metrics_parser.add_argument("--clicks", type=int, default=0)

    # Status command
    status_parser = subparsers.add_parser("status", help="Update entry status")
    status_parser.add_argument("--id", type=int, required=True)
    status_parser.add_argument("--set", required=True,
                              choices=["draft", "scheduled", "published", "archived"])

    # Stats command
    subparsers.add_parser("stats", help="Show publishing statistics")

    # Upcoming command
    upcoming_parser = subparsers.add_parser("upcoming", help="Show upcoming scheduled content")
    upcoming_parser.add_argument("--days", type=int, default=7)

    args = parser.parse_args()

    if args.command == "add":
        add_entry(args.platform, args.title, args.status, args.type,
                 args.date, args.url, args.notes)
    elif args.command == "list":
        list_entries(args.platform, args.status)
    elif args.command == "metrics":
        update_metrics(args.id, args.views, args.likes, args.comments,
                      args.shares, args.clicks)
    elif args.command == "status":
        update_status(args.id, args.set)
    elif args.command == "stats":
        show_stats()
    elif args.command == "upcoming":
        show_upcoming(args.days)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
