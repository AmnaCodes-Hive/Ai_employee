#!/usr/bin/env python3
"""
Gold Tier: Error Recovery & Graceful Degradation
Handles failures gracefully and attempts recovery
"""

import time
import random
from datetime import datetime
from pathlib import Path
import sys

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))
from audit_logger import logger

class ErrorRecovery:
    """
    Handles errors with retry logic and graceful degradation
    Gold Tier requirement: Error recovery and graceful degradation
    """

    def __init__(self, max_retries=3, base_delay=2):
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.failure_log = []

    def retry_with_backoff(self, func, *args, **kwargs):
        """
        Execute function with exponential backoff retry

        Args:
            func: Function to execute
            *args, **kwargs: Arguments for function

        Returns:
            (success: bool, result: any, attempts: int)
        """
        attempts = 0
        last_error = None

        while attempts < self.max_retries:
            try:
                result = func(*args, **kwargs)

                # Log success after retry
                if attempts > 0:
                    logger.log("recovery", {
                        "function": func.__name__,
                        "attempts": attempts + 1,
                        "action": "success_after_retry"
                    })

                return True, result, attempts + 1

            except Exception as e:
                attempts += 1
                last_error = e

                if attempts < self.max_retries:
                    # Exponential backoff with jitter
                    delay = self.base_delay * (2 ** (attempts - 1))
                    jitter = random.uniform(0, 1)
                    sleep_time = delay + jitter

                    logger.log("retry", {
                        "function": func.__name__,
                        "attempt": attempts,
                        "error": str(e),
                        "next_retry_in": sleep_time
                    })

                    time.sleep(sleep_time)

        # All retries exhausted
        logger.log_error(
            error_type="max_retries_exceeded",
            message=str(last_error),
            context={"function": func.__name__, "attempts": attempts},
            recovery_action="escalate_to_human"
        )

        return False, last_error, attempts

    def graceful_degrade(self, primary_func, fallback_func, *args, **kwargs):
        """
        Try primary function, fall back to simpler version on failure

        Args:
            primary_func: Main function to try
            fallback_func: Simpler fallback function
            *args, **kwargs: Arguments for both

        Returns:
            (used_primary: bool, result: any)
        """
        try:
            result = primary_func(*args, **kwargs)
            logger.log("degradation", {
                "primary": primary_func.__name__,
                "fallback": None,
                "used": "primary"
            })
            return True, result
        except Exception as e:
            logger.log("degradation", {
                "primary": primary_func.__name__,
                "fallback": fallback_func.__name__,
                "error": str(e),
                "used": "fallback"
            })

            try:
                result = fallback_func(*args, **kwargs)
                return False, result
            except Exception as fallback_error:
                logger.log_error(
                    error_type="fallback_failed",
                    message=str(fallback_error),
                    context={
                        "primary_error": str(e),
                        "primary_func": primary_func.__name__,
                        "fallback_func": fallback_func.__name__
                    },
                    recovery_action="escalate_to_human"
                )
                raise fallback_error

    def circuit_breaker(self, func, failure_threshold=5, recovery_timeout=60):
        """
        Circuit breaker pattern - stop calling failing service temporarily

        Args:
            func: Function to protect
            failure_threshold: Number of failures before opening circuit
            recovery_timeout: Seconds to wait before trying again

        Returns:
            CircuitBreaker instance
        """
        return CircuitBreaker(func, failure_threshold, recovery_timeout, logger)


class CircuitBreaker:
    """Circuit breaker pattern implementation"""

    STATE_CLOSED = "closed"      # Normal operation
    STATE_OPEN = "open"          # Failing, reject calls
    STATE_HALF_OPEN = "half_open"  # Testing if recovered

    def __init__(self, func, failure_threshold, recovery_timeout, logger):
        self.func = func
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.logger = logger

        self.failure_count = 0
        self.last_failure_time = None
        self.state = self.STATE_CLOSED

    def call(self, *args, **kwargs):
        """Call function with circuit breaker protection"""

        if self.state == self.STATE_OPEN:
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = self.STATE_HALF_OPEN
                self.logger.log("circuit_breaker", {
                    "action": "enter_half_open",
                    "function": self.func.__name__
                })
            else:
                raise Exception(f"Circuit breaker OPEN for {self.func.__name__}. Try again later.")

        try:
            result = self.func(*args, **kwargs)

            # Success - reset if was half-open
            if self.state == self.STATE_HALF_OPEN:
                self.state = self.STATE_CLOSED
                self.failure_count = 0
                self.logger.log("circuit_breaker", {
                    "action": "close_circuit",
                    "function": self.func.__name__
                })

            return result

        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()

            if self.failure_count >= self.failure_threshold:
                self.state = self.STATE_OPEN
                self.logger.log_error(
                    error_type="circuit_breaker_opened",
                    message=f"Circuit opened for {self.func.__name__}",
                    context={"failure_count": self.failure_count}
                )

            raise e


def safe_execute(func, default_return=None, log_errors=True):
    """
    Execute function safely, return default on failure

    Args:
        func: Function to execute
        default_return: Value to return on failure
        log_errors: Whether to log errors

    Returns:
        Function result or default_return
    """
    try:
        return func()
    except Exception as e:
        if log_errors:
            logger.log_error(
                error_type="safe_execute_failed",
                message=str(e),
                context={"function": func.__name__ if hasattr(func, '__name__') else 'anonymous'}
            )
        return default_return


# Global error recovery instance
recovery = ErrorRecovery()

if __name__ == "__main__":
    print("Testing Gold Tier Error Recovery...")

    # Test 1: Retry with backoff
    def flaky_function():
        if random.random() < 0.7:
            raise Exception("Random failure")
        return "Success!"

    print("\n1. Testing retry with backoff...")
    success, result, attempts = recovery.retry_with_backoff(flaky_function)
    print(f"   Success: {success}, Attempts: {attempts}")

    # Test 2: Graceful degradation
    def complex_operation():
        raise Exception("Complex failed")

    def simple_operation():
        return "Simple result"

    print("\n2. Testing graceful degradation...")
    used_primary, result = recovery.graceful_degrade(complex_operation, simple_operation)
    print(f"   Used primary: {used_primary}, Result: {result}")

    print("\n[OK] Error Recovery tests complete!")
