from collections import deque
import time


class SlidingWindowRateLimiter:
    def __init__(self, window_size: int = 10, max_requests: int = 1):
        self.window_size = window_size
        self.max_requests = max_requests
        self.user_history = {}

    def _cleanup_window(self, user_id: str, current_time: float) -> None:
        request_queue = self.user_history.get(user_id)

        if not request_queue:
            return

        while request_queue and current_time - request_queue[0] >= self.window_size:
            request_queue.popleft()

        if not request_queue:
            self.user_history.pop(user_id, None)

    def can_send_message(self, user_id: str) -> bool:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        request_queue = self.user_history.get(user_id)

        if request_queue is None:
            return True

        return len(request_queue) < self.max_requests

    def record_message(self, user_id: str) -> bool:
        if not self.can_send_message(user_id):
            return False

        current_time = time.time()
        request_queue = self.user_history.get(user_id)

        if request_queue is None:
            request_queue = deque()
            self.user_history[user_id] = request_queue

        request_queue.append(current_time)

        return True

    def time_until_next_allowed(self, user_id: str) -> float:
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        request_queue = self.user_history.get(user_id)

        if request_queue is None or len(request_queue) < self.max_requests:
            return 0.0

        wait = self.window_size - (current_time - request_queue[0])

        return max(0.0, wait)
