# AI Lab 7: Campus Helpdesk Assistant

Name: ____________________

Roll number: ____________________

## Purpose

This program reads a student's question and suggests a campus office. It uses simple keyword rules and BFS to find a route from the Helpdesk.

## PEAS

| Part | Description |
| --- | --- |
| Performance | Choose a suitable office, show a valid route, and give a helpful message. Use a fallback if no keyword matches. |
| Environment | A small campus map and questions typed by students. |
| Actuators | Print the office, route, and message. |
| Sensors | The student's typed question. |

## Campus map

```text
Helpdesk -> Admin Office, Student Center
Admin Office -> Helpdesk, Registration Desk, Finance Office
Student Center -> Helpdesk, IT Support, Library, Student Affairs
Registration Desk -> Admin Office
Finance Office -> Admin Office
IT Support -> Student Center
Library -> Student Center
Student Affairs -> Student Center
```

For a registration question, BFS starts at Helpdesk and reaches Registration Desk through Admin Office. The route is `Helpdesk -> Admin Office -> Registration Desk`.

## Steps

1. The program changes the question to lowercase and removes punctuation.
2. It splits the cleaned text into words.
3. It checks those words and a few phrases against the keyword list.
4. If a service is found, BFS searches the campus map and prints the route.
5. If no service is found, it asks the student to check with Helpdesk staff.

## AI ideas used

The Lab 7 pages list the topics from earlier labs but do not give the topic for each lab number. These are the matching ideas named in the manual:

| Program part | AI idea |
| --- | --- |
| Keyword rules | Rule-based AI and simple decisions. |
| Student question and printed answer | Agent input, action, and performance. |
| Campus map | Environment properties. It is treated as partially observable and deterministic. |
| BFS | Uninformed search on a graph. |
| Text cleanup and word matching | Basic NLP. |

## Example results

`sample_output.txt` contains the expected output for three known topics and one question the rules do not recognize. The unknown question gets a fallback message.

## Limitations

The program only knows the keywords in its list. It does not know current office hours or university rules. Students should confirm important information with campus staff.
