Source Line Tracker
Software engineering
Python · Git
Coarse_to_Fine_Line_Tracking
art/tracker.svg
Trace a line of code across revisions, even when a method moves and its contents change.

In our software engineering project, we asked a deceptively simple question. When a programmer moves a method and edits it in the same commit, where did each original line go?

## A small example

In the Counter fixture, line 7 reads `count++;`. After a method moves, the corresponding statement becomes `count += 1;` on line 11. An exact string search misses the connection.

## Matching in stages

Our tracker starts with four Git diff algorithms and keeps unambiguous matches as anchors. For unresolved lines it compares tokens, looks at neighbouring matches and tries to recover whole blocks. It returns `-1` when it cannot establish a match. That can mean a deletion or simply insufficient evidence.

## Reproduce the example

From the repository root, run the following with Python 3.10 or newer and Git installed.

    python3 main.py dataset/original/counter_v1.java dataset/modified/counter_v2.java

[Read about the ambiguity of repeated lines →](/blog/line-identity/)

## How well did it work?

Our combined benchmark scored 344 of 375 labelled old lines correctly (91.73%), including expected deletions. That breaks down to 75 of 77 on our group examples and 269 of 298 on Eclipse. We used these examples during development, so the next test is to see how well the approach transfers to unfamiliar repositories.

    python3 -m src.main.combined_benchmark --detailed
