# Async GitHub User Fetcher

Day 64-65 project - Learning async/await.

## What I Learned
- `async def` creates async functions
- `await` pauses and lets other tasks run
- `asyncio.gather()` runs multiple tasks simultaneously
- `aiohttp` is async version of `requests`
- `async with` for async context managers
- `*` unpacks lists into arguments

## Performance
Fetching 5 users:
- Synchronous: ~5 seconds
- Asynchronous: ~0.87 seconds (5.7x faster!)

## Usage
```python
asyncio.run(main())
```