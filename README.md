# Retry & Backoff Learning Prototype

A Days 1–2 learning prototype for the Meridian Pivot sprint.

## Objective

The goal of this prototype was to independently learn an unfamiliar technology and demonstrate it through a small working application.

The unfamiliar technology explored in this project is retry and exponential backoff using the Python Tenacity library.

## What the Prototype Does

The application attempts to retrieve inventory information from a mock warehouse API.

If the API is temporarily unavailable, Tenacity automatically retries the request instead of immediately giving up.

The delay between failed attempts increases using exponential backoff.

## Architecture

Python Client
      |
      v
Tenacity Retry/Backoff
      |
      v
Mock Warehouse API
      |
      v
Inventory Response

## Technologies Used

- Python
- Tenacity
- Requests
- Flask
- JSON

## Files

- `retry_demo.py` - demonstrates retry and exponential backoff
- `mock_api.py` - provides a small mock inventory API
- `learning-journal.md` - records learning, blockers, errors, fixes, and testing
- `requirements.txt` - Python dependencies

## Running the Prototype

Create and activate a virtual environment:

python3 -m venv venv

source venv/bin/activate

Install the dependencies:

pip install -r requirements.txt

Start the mock API:

python mock_api.py

In another terminal, run:

python retry_demo.py

## Testing Retry Behaviour

To demonstrate failure handling, stop the mock API and run:

python retry_demo.py

The program will retry the failed request several times before reporting that the retry attempts were exhausted.

Start the mock API again and the request should succeed normally.

## Learning Outcome

This prototype demonstrates how retry and exponential backoff can improve the reliability of applications that depend on external APIs.
