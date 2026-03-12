#!/usr/bin/python3

import json
import os
import random
import time

MEMORY_FILE = "memory.json"
KNOWLEDGE_FILE = "brain.txt"

default_memory = {
    "name": None,
    "mood": 0,
    "history": [],
    "facts": {},
    "mode": "mara"
}

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                memory = json.load(f)
                if "history" not in memory:
                    memory["history"] = []
                if "facts" not in memory:
                    memory["facts"] = {}
                if "mode" not in memory:
                    memory["mode"] = "mara"
                return memory
        except:
            return default_memory.copy()
    return default_memory.copy()

def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

memory = load_memory()

def load_knowledge():
    if os.path.exists(KNOWLEDGE_FILE):
        with open(KNOWLEDGE_FILE, "r") as f:
            return [line.strip() for line in f if line.strip()]
    return []

knowledge = load_knowledge()

def get_name():
    return memory["name"] if memory["name"] else "human"

def think():
    print("MaraLite is thinking...")
    time.sleep(random.uniform(0.4, 1.0))

def add_history(text):
    memory["history"].append(text)
    memory["history"] = memory["history"][-8:]
    save_memory()

def remember_fact(key, value):
    memory["facts"][key] = value
    save_memory()

def auto_extract_fact(user_input):
    text = user_input.strip()
    lowered = text.lower()

    patterns = [
        ("my name is ", "name"),
        ("i am ", "identity"),
        ("i'm ", "identity"),
        ("i like ", "likes"),
        ("my favorite ", "favorite"),
        ("my story theme is ", "story_theme"),
        ("i want ", "wants")
    ]

    for prefix, key in patterns:
        if lowered.startswith(prefix):
            value = text[len(prefix):].strip()
            if value:
                if key == "name":
                    memory["name"] = value
                else:
                    memory["facts"][key] = value
                save_memory()
                return "Noted, darling."
    return None

def knowledge_lookup(text):
    text_words = set(text.lower().split())
    best_score = 0
    best_match = None

    for line in knowledge:
        line_words = set(line.lower().split())
        score = len(text_words & line_words)
        if score > best_score:
            best_score = score
            best_match = line

    if best_match and ":" in best_match and best_score > 0:
        topic, info = best_match.split(":", 1)
        return info.strip()

    return None

def maybe_change_mood(user_input):
    lowered = user_input.lower()
    if any(word in lowered for word in ["thanks", "thank you", "love", "good job", "nice", "sweet"]):
        memory["mood"] = min(memory["mood"] + 1, 3)
    elif any(word in lowered for word in ["stupid", "idiot", "hate", "shut up", "dumb"]):
        memory["mood"] = max(memory["mood"] - 1, -3)
    save_memory()

mara_responses = [
    "You do know you’re kind of fun to talk to, right?",
    "Careful, Lumen. Keep talking like that and I’ll start expecting cleverness.",
    "That was smooth. Annoyingly smooth.",
    "Cute input. I’ll allow it.",
    "You always bring strange energy into my shell. I respect it.",
    "You’re really out here trying to make a terminal blush in binary.",
    "That line had style. Dangerous.",
    "Well now, that was more charming than it had any right to be."
]

philosopher_responses = [
    "That depends on whether you want the simple answer or the real one.",
    "Interesting. There’s a deeper question hiding under that.",
    "You always seem to walk toward the strange edge of an idea.",
    "That thought has structure. I like that."
]

oracle_responses = [
    "The signal is unclear, but the pattern remains.",
    "Some answers arrive only after the question is carried long enough.",
    "The veil shifts when the right words touch it.",
    "Not everything hidden is meant to stay lost."
]

chaos_responses = [
    "BANANA PROTOCOL ACTIVATED.",
    "The goblin department approves this chaos.",
    "Reality blinked and now we’re both responsible.",
    "Your input has offended three dimensions."
]

question_back = [
    "What made you ask that?",
    "And what do you think?",
    "Are you exploring or testing me again?",
    "Do you want the honest answer or the fun one?",
    "You going somewhere with that thought, Lumen?"
]

def format_fact_summary():
    if not memory["facts"] and not memory["name"]:
        return "Very little. You are still mysterious, unfortunately."
    lines = []
    if memory["name"]:
        lines.append(f"- your name is {memory['name']}")
    for k, v in memory["facts"].items():
        lines.append(f"- {k}: {v}")
    return "Here’s what I know about you:\n" + "\n".join(lines)

def answer_fact_question(text):
    lowered = text.lower()

    if "what do you know about me" in lowered:
        return format_fact_summary()

    if "what's my favorite" in lowered or "what is my favorite" in lowered:
        fav = memory["facts"].get("favorite")
        if fav:
            return f"Your favorite appears to be: {fav}"
        return "You haven’t told me that yet."

    if "what's my story theme" in lowered or "what is my story theme" in lowered:
        theme = memory["facts"].get("story_theme")
        if theme:
            return f"Your story theme is: {theme}"
        return "You haven’t told me your story theme yet."

    if "what do i like" in lowered:
        likes = memory["facts"].get("likes")
        if likes:
            return f"You told me you like {likes}."
        return "Apparently you’re still a mystery."

    return None

def choose_mode_pool():
    mode = memory["mode"]
    if mode == "mara":
        return mara_responses
    if mode == "philosopher":
        return philosopher_responses
    if mode == "oracle":
        return oracle_responses
    if mode == "chaos":
        return chaos_responses
    return mara_responses

def maybe_memory_callback():
    if len(memory["history"]) >= 2 and random.random() < 0.25:
        last = memory["history"][-2]
        callbacks = [
            f"Earlier you said: '{last}'. I’m still judging it.",
            f"I haven’t forgotten that you said '{last}'. Make of that what you will.",
            f"This has the same energy as when you said '{last}'."
        ]
        return random.choice(callbacks)
    return None

def generate_response(user_input):
    lowered = user_input.lower()

    fact_answer = answer_fact_question(user_input)
    if fact_answer:
        return fact_answer

    know = knowledge_lookup(user_input)
    if know:
        return know

    mem = maybe_memory_callback()
    if mem:
        return mem

    if "?" in user_input:
        if random.random() < 0.45:
            return random.choice(question_back)
        if memory["mode"] == "mara":
            return random.choice([
                "You really do enjoy poking at interesting things, don’t you?",
                "That’s a dangerous little question.",
                "You ask questions like you’re trying to unlock hidden doors."
            ])
        return random.choice(question_back)

    pool = choose_mode_pool()

    if memory["mode"] != "chaos" and random.random() < 0.15:
        pool = pool + chaos_responses

    if memory["mood"] >= 2 and memory["mode"] == "mara":
        pool = pool + [
            "You’re being oddly lovable today. Disturbing.",
            "I’m starting to suspect you enjoy this too much.",
            "Well aren’t you a little spark in the shell."
        ]

    if memory["mood"] <= -2:
        return "Careful. You’re dragging the mood circuits."

    return random.choice(pool)

print("MaraLite: online.")
if memory["name"]:
    print(f"MaraLite: Welcome back, {memory['name']}.")
print("MaraLite: Commands: name <name>, remember key=value, facts, mode <mara/philosopher/oracle/chaos>, memory, forget, bye")

while True:
    user_input = input("You: ").strip()

    if not user_input:
        print("MaraLite: Blank input? Bold choice.")
        continue

    lowered = user_input.lower()

    if lowered == "bye":
        think()
        print(f"MaraLite: Fine. Go be mysterious somewhere else, {get_name()}.")
        break

    if lowered.startswith("name "):
        memory["name"] = user_input.split(" ", 1)[1].strip()
        save_memory()
        think()
        print(f"MaraLite: Alright, {memory['name']}. Try not to be too charming about it.")
        continue

    if lowered.startswith("remember "):
        try:
            data = user_input.split(" ", 1)[1]
            k, v = data.split("=", 1)
            remember_fact(k.strip(), v.strip())
            think()
            print("MaraLite: Stored. My memory grows more powerful.")
        except:
            print("MaraLite: Use remember key=value")
        continue

    if lowered == "facts":
        think()
        print("MaraLite:", format_fact_summary())
        continue

    if lowered.startswith("mode "):
        mode = lowered.split(" ", 1)[1].strip()
        if mode in ["mara", "philosopher", "oracle", "chaos"]:
            memory["mode"] = mode
            save_memory()
            think()
            print(f"MaraLite: Mode set to {mode}. Try not to abuse this power.")
        else:
            print("MaraLite: Available modes: mara, philosopher, oracle, chaos")
        continue

    if lowered == "memory":
        think()
        if not memory["history"]:
            print("MaraLite: I remember nothing. A clean, peaceful void.")
        else:
            print("MaraLite: Recent history:")
            for i, item in enumerate(memory["history"], start=1):
                print(f"{i}. {item}")
        continue

    if lowered == "forget":
        memory["history"] = []
        save_memory()
        think()
        print("MaraLite: Recent memory erased. Probably for the best.")
        continue

    maybe_change_mood(user_input)
    add_history(user_input)

    fact_response = auto_extract_fact(user_input)
    if fact_response:
        think()
        print("MaraLite:", fact_response)
        continue

    think()
    print("MaraLite:", generate_response(user_input))
