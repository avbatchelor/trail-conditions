"""
Test script to force an error for Sentry logging verification.
This script intentionally raises an exception to test webhook logging
and company data context in Sentry.
"""


def force_test_error():
    """
    Intentionally raises a ValueError to test Sentry error logging.
    This will help verify that company data context is properly captured
    in webhooks and Sentry logs.
    """
    # Simulate some processing before the error
    test_data = {
        "trail_id": 12345,
        "condition": "icy",
        "location": "Mt. Washington"
    }

    # Force an error by dividing by zero
    result = 100 / 0

    return result


if __name__ == "__main__":
    print("Starting test error logging...")
    try:
        force_test_error()
    except Exception as e:
        # Re-raise to ensure it reaches Sentry
        raise
