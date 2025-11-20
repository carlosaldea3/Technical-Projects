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

# ------------- BUILD TOPIC PREFERENCES -------------

def build_topic_prefs(user_name):
    """
    Turn the list of liked areas into a preference score per topic.
    For now, every liked topic is treated equally.
    """
    if user_name not in users:
        return {}
    liked_topics = users[user_name]["likes"]

    # Count how often each topic appears (in case of duplicates)
    counts = {}
    for topic in liked_topics:
        counts[topic] = counts.get(topic, 0) + 1

    if not counts:
        return {}

    # Normalize so biggest count = 1.0
    max_count = max(counts.values())
    prefs = {topic: count / max_count for topic, count in counts.items()}
    return prefs

# ------------- VIDEO QUALITY SCORE -------------

def video_quality(video):
    """
    Engagement quality:
    (likes + comments) / views
    10 likes on 100 views > 10 likes on 100000 views
    """
    views = max(video["views"], 1)
    return (video["likes"] + video["comments"]) / views

# ------------- TOPIC MATCH SCORE -------------

def topic_match(video, prefs):
    """
    How well this video's topics match the user's liked areas.
    We average the preference of all topics in the video.
    """
    if not prefs or not video["topics"]:
        return 0.0

    scores = [prefs.get(t, 0.0) for t in video["topics"]]
    return sum(scores) / len(video["topics"])

# ------------- FINAL RECOMMENDATION SCORE -------------

def recommendation_score(video, prefs):
    """
    Final score = 70% topic match + 30% video quality.
    """
    t = topic_match(video, prefs)
    q = video_quality(video)
    return 0.7 * t + 0.3 * q

# ------------- RECOMMENDATION FUNCTION -------------

def recommend_for_user(user_name, limit=5):
    """
    For a given user:
      - build their topic preferences
      - score ALL videos
      - sort them best to worst
    """
    if user_name not in users:
        print("User not found.")
        return []

    prefs = build_topic_prefs(user_name)
    scored = []

    for vid_id, video in videos.items():
        score = recommendation_score(video, prefs)
        scored.append((score, vid_id))

    scored.sort(reverse=True)   # highest score first
    return scored[:limit]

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
