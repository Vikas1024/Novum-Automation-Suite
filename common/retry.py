from common.logger import get_logger

logger = get_logger()


def retry_on_exception(attempts=None, delay=1):
    import functools
    import time
    from common.config import load_config

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            config = load_config() or {}
            retry_conf = config.get("retry") or {}
            max_attempts = attempts or retry_conf.get("attempts", 1)
            delay_seconds = retry_conf.get("delay", delay)

            last_exc = None
            for i in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    print(f"Attempt {i+1}/{max_attempts} failed: {e}")
                    time.sleep(delay_seconds)
            raise last_exc

        return wrapper
    return decorator
