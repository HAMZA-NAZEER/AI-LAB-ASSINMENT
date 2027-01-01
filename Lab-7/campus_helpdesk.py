"""A small rule-based campus helpdesk assistant for AI Lab 7.

This beginner-level program cleans a student's query, matches keywords,
and uses breadth-first search (BFS) to find a route to the right service.
"""

from collections import deque
import re
import sys


# PEAS summary
# Performance: correct service, a valid shortest route, and a safe fallback.
# Environment: a small, fixed campus support map and student text queries.
# Actuators: print a service, route, guidance message, or fallback message.
# Sensors: the text entered by the student.

START_LOCATION = "Helpdesk"

# The graph is undirected. Each location is connected to its neighbors.
CAMPUS_MAP = {
    "Helpdesk": ["Admin Office", "Student Center"],
    "Admin Office": ["Helpdesk", "Registration Desk", "Finance Office"],
    "Student Center": ["Helpdesk", "IT Support", "Library", "Student Affairs"],
    "Registration Desk": ["Admin Office"],
    "Finance Office": ["Admin Office"],
    "IT Support": ["Student Center"],
    "Library": ["Student Center"],
    "Student Affairs": ["Student Center"],
}

# Simple keyword rules map query words or phrases to campus services.
SERVICE_RULES = [
    {
        "name": "Registration Desk",
        "keywords": ["registration", "enrollment", "enrolment", "add course", "course add"],
        "guidance": "Ask the Registration Desk about course registration and enrollment.",
    },
    {
        "name": "Admin Office",
        "keywords": ["admission", "apply", "application"],
        "guidance": "Ask the Admin Office about admissions and applications.",
    },
    {
        "name": "Finance Office",
        "keywords": ["fee", "fees", "tuition", "payment", "scholarship"],
        "guidance": "Ask the Finance Office about fees, payments, or scholarships.",
    },
    {
        "name": "IT Support",
        "keywords": ["wifi", "wi fi", "password", "computer", "laptop", "internet", "it support"],
        "guidance": "Ask IT Support for help with Wi-Fi, passwords, or computers.",
    },
    {
        "name": "Library",
        "keywords": ["library", "book", "borrow"],
        "guidance": "Ask the Library desk about books and borrowing.",
    },
    {
        "name": "Student Affairs",
        "keywords": ["counseling", "counselling", "wellbeing", "student affairs"],
        "guidance": "Contact Student Affairs for general student support.",
    },
]


def clean_and_tokenize(query):
    """Lowercase text, remove punctuation, and return cleaned words."""
    cleaned_text = re.sub(r"[^a-z0-9\s]", " ", query.lower())
    cleaned_text = " ".join(cleaned_text.split())
    tokens = cleaned_text.split()
    return cleaned_text, tokens


def classify_query(cleaned_text, tokens):
    """Find a service using one-word keywords and short phrases."""
    padded_text = " " + cleaned_text + " "

    for rule in SERVICE_RULES:
        for keyword in rule["keywords"]:
            if " " in keyword:
                if " " + keyword + " " in padded_text:
                    return rule
            elif keyword in tokens:
                return rule

    return None


def breadth_first_search(graph, start, goal):
    """Return a shortest route as a list of locations, or None if unreachable."""
    if start not in graph or goal not in graph:
        return None

    queue = deque([start])
    parent = {start: None}

    while queue:
        current_location = queue.popleft()

        if current_location == goal:
            break

        for neighbor in graph[current_location]:
            if neighbor not in parent:
                parent[neighbor] = current_location
                queue.append(neighbor)

    if goal not in parent:
        return None

    route = []
    current_location = goal
    while current_location is not None:
        route.append(current_location)
        current_location = parent[current_location]

    route.reverse()
    return route


def answer_query(query):
    """Clean, classify, search, and prepare a response for one query."""
    cleaned_text, tokens = clean_and_tokenize(query)
    service = classify_query(cleaned_text, tokens)

    if service is None:
        return {
            "service": None,
            "route": None,
            "guidance": (
                "I could not match that topic. Please ask the campus Helpdesk "
                "staff directly; this simple assistant may not know every service."
            ),
        }

    route = breadth_first_search(CAMPUS_MAP, START_LOCATION, service["name"])
    return {
        "service": service["name"],
        "route": route,
        "guidance": service["guidance"],
    }


def print_answer(query):
    """Print one query and the assistant's response."""
    result = answer_query(query)
    print("Student query:", query)

    if result["service"] is None:
        print("Detected service: Unknown")
        print("Route: Not available")
    else:
        print("Detected service:", result["service"])
        print("BFS route:", " -> ".join(result["route"]))

    print("Guidance:", result["guidance"])
    print("-" * 72)


def run_demo():
    """Show three known topics and one unknown topic for the lab evidence."""
    sample_queries = [
        "Where can I get help with registration?",
        "I need to reset my Wi-Fi password.",
        "How do I pay my tuition fees?",
        "I want to join the football club.",
    ]

    for query in sample_queries:
        print_answer(query)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
        return

    print("Campus Helpdesk Assistant")
    print("Type a question, or type 'quit' to stop.")

    while True:
        query = input("\nYour question: ").strip()
        if query.lower() == "quit":
            print("Goodbye.")
            break
        if query:
            print_answer(query)


if __name__ == "__main__":
    main()
