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
