# Simple YouTube-style recommendation demo
# Users say what AREAS (topics) they like.
# The algorithm only decides the ORDER of videos.

# ------------- VIDEO DATABASE -------------

videos = {
    "v1": {
        "title": "Asking Stanford Students How They Got Into Stanford | GPA, SAT/ACT, Clubs, etc.",
        "topics": ["college", "education", "interviews"],
        "views": 359000,
        "likes": 5700,
        "comments": 500,
    },
    "v2": {
        "title": "a bookish day in Edinburgh",
        "topics": ["books", "travel", "vlog"],
        "views": 193000,
        "likes": 13000,
        "comments": 900,
    },
    "v3": {
        "title": "What I Do While Ryan Films Travel Videos",
        "topics": ["travel", "lifestyle", "vlog"],
        "views": 3700000,
        "likes": 81000,
        "comments": 3000,
    },
    "v4": {
        "title": "100 People Vs World's Biggest Trap!",
        "topics": ["challenge", "mrbeast", "entertainment"],
        "views": 69370985,
        "likes": 1500000,
        "comments": 60000,
    },
    "v5": {
        "title": "Acting High in Job Interviews (+9 Other Pranks)",
        "topics": ["pranks", "comedy", "jobs"],
        "views": 886000,
        "likes": 15000,
        "comments": 1500,
    },
    "v6": {
        "title": "Impractical Jokers: IRL",
        "topics": ["pranks", "comedy", "entertainment"],
        "views": 9800000,
        "likes": 245000,
        "comments": 10000,
    },
}

# ------------- USERS & AREAS THEY LIKE -------------

users = {
    "sukhvir": {
        # areas this user enjoys watching
        "likes": ["pranks", "comedy", "entertainment", "challenge", "mrbeast"],
    },
    "amaia": {
        "likes": ["books", "travel", "college", "education", "vlog"],
    },
    "niclas": {
        "likes": ["travel", "vlog", "lifestyle", "entertainment"],
    },
}

# ------------- DISPLAY FEED -------------

def show_feed(user_name, recs):
    print("\nRecommendations for", user_name.capitalize())
    print("-" * 40)
    for rank, (score, vid_id) in enumerate(recs, start=1):
        v = videos[vid_id]
        print(f"#{rank}  {v['title']}")
        print("Topics:", ", ".join(v["topics"]))
        print("Views :", v["views"], " Likes:", v["likes"])
        print("Score :", round(score, 6))
        print("-" * 40)

# ------------- MAIN -------------

if __name__ == "__main__":
    print("Users:", ", ".join(users.keys()))
    name = input("Enter user: ").strip().lower()
    recs = recommend_for_user(name)
    if recs:
        show_feed(name, recs)
    else:
        print("No recommendations.")
