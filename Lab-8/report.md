# Lab 8 Report

## Agent design (PEAS)

- **Performance:** identify the right campus service, provide a short valid route, and give a safe message for unknown questions.
- **Environment:** a small campus map and text questions from students.
- **Actuators:** print the service, route, and guidance.
- **Sensors:** read the student's typed question.

## Implementation

The program lowercases a question, removes punctuation, and splits it into words. A small set of keyword rules chooses one of six services. An undirected graph stores eight campus locations. Breadth-first search (BFS) finds a shortest path from the Helpdesk to the chosen service.

The project connects basic Python input/output and conditions with strings, lists, dictionaries, functions, and a queue. It also demonstrates an agent description (PEAS), rule-based decisions, graph representation, and uninformed search (BFS).

## Example checks

The `--demo` mode checks registration, Wi-Fi, fee payment, and an unknown football-club question. Recognized queries show a destination and route. The unknown query directs the student to ask Helpdesk staff.

## Short revision checklist

- Review Python variables, input/output, conditions, loops, and functions.
- Practice string cleaning and list/dictionary use.
- Explain PEAS and how the graph represents campus locations.
- Explain how BFS uses a queue and returns a shortest route in an unweighted graph.
- Test at least three known queries and one unknown query.
