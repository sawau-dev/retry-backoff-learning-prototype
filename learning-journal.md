# Learning & Blocker Journal

## Tool
Tenacity - Retry and Backoff

## Day 1

### Goal
Learn how retry and backoff can be used to make API requests more reliable.

### What I Learned
- API requests can fail temporarily.
- A retry mechanism allows the program to try the request again.
- Backoff increases the waiting time between failed attempts.
- Tenacity can automatically control retries in Python.
- Retry limits prevent a program from retrying forever.

### Mini-Prototype

The prototype requests inventory data from a mock warehouse API.

Flow:

Python Client
    |
    v
Warehouse API
    |
    +-- Success -> Return inventory
    |
    +-- Failure -> Retry with backoff

### Real Blockers

#### Blocker 1

Problem:

The first test intentionally connected to a port where no API was running.

Result:

The request failed, but Tenacity retried automatically before stopping.

What I learned:

I learned that retry logic can handle temporary API failures without immediately crashing the application.


#### Blocker 2

Problem:

The mock API initially failed to start because of a Python syntax error.

Error:

SyntaxError: invalid syntax

Cause:

There was an extra character after:

app.run(port=9999)

Fix:

I removed the extra character and ran the API again.

Result:

The Flask mock API started successfully.


#### Blocker 3

Problem:

Opening the root URL returned:

Not Found

Cause:

The Flask application only had an /inventory route.

Fix:

I opened:

http://127.0.0.1:9999/inventory

Result:

The API returned the inventory JSON successfully.


## Testing

Successful API response:

Product ID: LAP001
Product: Laptop
Quantity: 25

Failure test:

When the API was stopped, the application automatically retried several times before reporting that all retries had failed.


## Time

Planned time:
[Enter your planned time]

Actual time:
[Enter the actual time]


## What I Learned

I learned how retry and exponential backoff improve the reliability of applications that depend on external APIs. Instead of immediately failing when a request cannot be completed, the application can wait and retry automatically.o

