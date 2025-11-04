import random
import time

from SlidingWindowRateLimiter import SlidingWindowRateLimiter


def log_message(limiter: SlidingWindowRateLimiter, message_id: int) -> None:
    user_id = message_id % 5 + 1
    allowed = limiter.record_message(str(user_id))
    wait_time = limiter.time_until_next_allowed(str(user_id))
    status = '✓' if allowed else f'× (очікування {wait_time:.1f}с)'
    print(f"Повідомлення {message_id:2d} | Користувач {user_id} | {status}")


def run_series(limiter: SlidingWindowRateLimiter, start: int, end: int) -> None:
    for message_id in range(start, end + 1):
        log_message(limiter, message_id)
        time.sleep(random.uniform(0.1, 1.0))


def test_rate_limiter():
    limiter = SlidingWindowRateLimiter(window_size=10, max_requests=1)

    print("\n=== Симуляція потоку повідомлень ===")
    run_series(limiter, 1, 10)

    print("\nОчікуємо 4 секунди...")
    time.sleep(4)

    print("\n=== Нова серія повідомлень після очікування ===")
    run_series(limiter, 11, 20)


if __name__ == "__main__":
    test_rate_limiter()
