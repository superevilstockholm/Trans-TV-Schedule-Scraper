import random

import aiohttp
from bs4 import BeautifulSoup

from fake_useragent import UserAgent
from fake_useragent.utils import BrowserUserAgentData


class TransTVSchedule:
    URL = "https://www.transtv.co.id/schedule"

    def __init__(self, timeout: int = 15, retries: int = 3):
        self.useragents: list[BrowserUserAgentData] = UserAgent().data_browsers
        self.session: aiohttp.ClientSession | None = None
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self.retries = retries

    async def __aenter__(self):
        await self._create_session()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.close()

    async def _create_session(self):
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession(timeout=self.timeout)

    async def _ensure_session(self):
        if self.session is None or self.session.closed:
            await self._create_session()

    async def _reset_session(self):
        if self.session and not self.session.closed:
            await self.session.close()
        self.session = None
        await self._create_session()

    def _random_useragent(self) -> str:
        return random.choice(self.useragents)["useragent"]

    async def _fetch(self) -> BeautifulSoup:
        last_error = None
        for attempt in range(self.retries):
            try:
                await self._ensure_session()
                async with self.session.get(
                    self.URL,
                    headers={
                        "Origin": "https://www.transtv.co.id",
                        "Referer": self.URL,
                        "User-Agent": self._random_useragent(),
                    },
                ) as response:
                    response.raise_for_status()
                    html = await response.text()
                return BeautifulSoup(html, "html.parser")
            except (aiohttp.ClientError) as e:
                last_error = e
                if attempt < self.retries - 1:
                    await self._reset_session()
                else:
                    raise last_error

    @staticmethod
    def _parse_programs(container) -> list[dict]:
        return [
            {
                "time": item.h6.get_text(strip=True),
                "title": item.a.get_text(strip=True),
            }
            for item in container.select(".sche__programsList")
        ]

    async def today_schedule(self) -> list[dict]:
        soup = await self._fetch()
        section = soup.select_one("section.sche__programsBox--active")
        return [] if section is None else self._parse_programs(section)

    async def all_schedule(self) -> list[dict]:
        soup = await self._fetch()
        return [
            {
                "date": day["id"],
                "programs": self._parse_programs(day),
            }
            for day in soup.select("section.sche__programsBox")
        ]

    async def close(self):
        if self.session and not self.session.closed:
            await self.session.close()
        self.session = None