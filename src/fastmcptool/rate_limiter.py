"""
Simple token-bucket rate limiter and decorator for MCP tools.

Usage:
    from fastmcptool.rate_limiter import rate_limit

    @mcp.tool()
    @rate_limit(rate=5, capacity=10, key_prefix="global")
    def get_stock_price(...):
        ...

Behavior:
- Global limit if all tools use same key_prefix
- Per-client if caller passes `client_id` kwarg to tool (optional)
- Raises RuntimeError when limit is exceeded (will be returned to client)
"""
from time import time
from threading import Lock
from functools import wraps
from typing import Callable, Optional


class TokenBucket:
    def __init__(self, rate: float, capacity: int):
        self.rate = float(rate)  # tokens per second
        self.capacity = int(capacity)
        self.tokens = float(capacity)
        self.timestamp = time()
        self.lock = Lock()

    def consume(self, amount: float = 1.0) -> bool:
        with self.lock:
            now = time()
            elapsed = now - self.timestamp
            # refill
            self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
            self.timestamp = now
            if self.tokens >= amount:
                self.tokens -= amount
                return True
            return False


class RateLimiter:
    def __init__(self, default_rate: float = 5.0, default_capacity: int = 10):
        # map key -> TokenBucket
        self.buckets = {}
        self.lock = Lock()
        self.default_rate = default_rate
        self.default_capacity = default_capacity

    def get_bucket(self, key: str, rate: Optional[float] = None, capacity: Optional[int] = None) -> TokenBucket:
        with self.lock:
            if key not in self.buckets:
                r = rate if rate is not None else self.default_rate
                c = capacity if capacity is not None else self.default_capacity
                self.buckets[key] = TokenBucket(rate=r, capacity=c)
            return self.buckets[key]

    def allow(self, key: str, amount: float = 1.0, rate: Optional[float] = None, capacity: Optional[int] = None) -> bool:
        bucket = self.get_bucket(key, rate=rate, capacity=capacity)
        return bucket.consume(amount)


# A global limiter instance that can be imported and reused
global_rate_limiter = RateLimiter()


def rate_limit(rate: float = None, capacity: int = None, key_prefix: str = "global") -> Callable:
    """Decorator factory to rate-limit tool calls.

    - `rate`: tokens per second
    - `capacity`: max burst tokens
    - `key_prefix`: prefix used to build bucket key; if tool call includes `client_id` kwarg,
      limiter will use `{key_prefix}:{client_id}` for per-client limits; otherwise uses `{key_prefix}`.
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # determine key
            client_id = kwargs.get("client_id")
            if client_id:
                key = f"{key_prefix}:{client_id}"
            else:
                key = f"{key_prefix}"

            allowed = global_rate_limiter.allow(key, amount=1.0, rate=rate, capacity=capacity)
            if not allowed:
                # Raise a clear error; MCP client will receive this as failure
                raise RuntimeError(f"Rate limit exceeded for '{key}'. Try again later.")
            return func(*args, **kwargs)

        return wrapper

    return decorator
