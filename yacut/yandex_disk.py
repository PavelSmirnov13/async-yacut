"""Асинхронная загрузка файлов на Яндекс.Диск через aiohttp."""
import asyncio

import aiohttp
from flask import current_app

from yacut import db
from yacut.models import URLMap
from yacut.utils import get_unique_short_id

DISK_API_BASE = 'https://cloud-api.yandex.net/v1/disk/resources'


async def _upload_one(session, file_storage) -> dict:
    """Загрузить один файл на Диск и вернуть имя + ссылку."""
    filename = file_storage.filename
    token = current_app.config['DISK_TOKEN']
    headers = {'Authorization': f'OAuth {token}'}
    path = 'app:/' + filename

    async with session.get(
        f'{DISK_API_BASE}/upload',
        headers=headers,
        params={'path': path, 'overwrite': 'true'},
    ) as resp:
        resp.raise_for_status()
        upload_href = (await resp.json())['href']

    data = file_storage.read()
    async with session.put(upload_href, data=data) as resp:
        resp.raise_for_status()

    async with session.get(
        f'{DISK_API_BASE}/download',
        headers=headers,
        params={'path': path},
    ) as resp:
        resp.raise_for_status()
        download_href = (await resp.json())['href']

    return {'filename': filename, 'original': download_href}


async def _upload_all(files) -> list:
    """Загрузить все файлы конкурентно через одну сессию aiohttp."""
    async with aiohttp.ClientSession() as session:
        tasks = [_upload_one(session, f) for f in files]
        return await asyncio.gather(*tasks)


def upload_files(files) -> list:
    """Синхронная обёртка: загрузить файлы и сохранить URLMap."""
    results = asyncio.run(_upload_all(files))
    output = []
    for item in results:
        short = get_unique_short_id()
        db.session.add(
            URLMap(original=item['original'], short=short)
        )
        output.append({
            'filename': item['filename'],
            'short': short,
        })
    db.session.commit()
    return output
