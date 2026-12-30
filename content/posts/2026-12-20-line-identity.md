Source Line Tracker — Which closing brace is which?
Software engineering
Why identical text can be weak evidence when tracking code through a refactor.

Take a file with two short methods. Swap their order. Then ask a line tracker where the closing brace of the first method went.

    void reset() {
        count = 0;
    }
    int value() {
        return count;
    }

Both braces have exactly the same text. Matching the nearest brace by line number would leave each one in place, even though its method moved.

## Start with something distinctive

I'd first look for the line containing `return count;`. If that statement appears once on each side, its match gives us an anchor. The brace immediately after it now has evidence in its favour. We can make the same argument for `count = 0;`.

That reasoning gets weaker when someone adds a nested block. A brace just below the return statement might now close an if statement. A tracker needs a way to leave a match unresolved.

## What I want to measure

On a benchmark, I'd separate incorrect matches from missing ones. If I make the tracker more cautious, precision might improve simply because the hardest cases disappeared from its predictions. I'd report how many of the labelled lines it attempted alongside how many of those attempts it got right.

[Explore the line tracker →](/projects/tracker/)
