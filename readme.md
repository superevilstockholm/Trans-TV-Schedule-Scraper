# Trans TV Schedule Scraper

Simple asynchronous scraper for retrieving the latest Trans TV program schedule.

## Installation

```bash
pip install aiohttp beautifulsoup4 fake-useragent

# or

pip install -r requirements.txt
```

Clone this repository:

```bash
git clone https://github.com/<your-username>/trans-tv-schedule-scraper.git
cd trans-tv-schedule-scraper
```

---

## Usage

### Using `async with` (Recommended)

```python
import asyncio

from schedules import TransTVSchedule

async def main():
    async with TransTVSchedule() as tv:
        print(await tv.today_schedule())
        print(await tv.all_schedule())

asyncio.run(main())
```

---

### Manual Session Management

```python
import asyncio

from schedules import TransTVSchedule

async def main():
    tv = TransTVSchedule()

    print(await tv.today_schedule())
    print(await tv.all_schedule())

    await tv.close()

asyncio.run(main())
```

---

## Methods

### `today_schedule()`

Returns today's TV schedule.

```python
[
    {
        "time": "05:00",
        "title": "ISLAM ITU INDAH"
    },
    {
        "time": "06:30",
        "title": "INSERT PAGI"
    }
]
```

---

### `all_schedule()`

Returns the complete weekly schedule.

```python
[
    {
        "date": "2026-06-27",
        "programs": [
            {
                "time": "05:00",
                "title": "ISLAM ITU INDAH"
            },
            {
                "time": "06:30",
                "title": "INSERT PAGI"
            }
        ]
    }
]
```

---

## Features

- Asynchronous with `aiohttp`
- Automatic `ClientSession` management
- Random User-Agent for every request
- Automatic session reuse
- Configurable request timeout
- Supports `async with`
- Lightweight and easy to integrate
