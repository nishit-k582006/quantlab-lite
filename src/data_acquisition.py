def fetch_tri_chunk(index_name, start_date, end_date):
    """
    Download one chunk of TRI data directly from NIFTY Indices.
    """

    start_str = pd.Timestamp(start_date).strftime("%d-%b-%Y")
    end_str = pd.Timestamp(end_date).strftime("%d-%b-%Y")

    payload = {
        "cinfo": (
            f"{{'name':'{index_name}',"
            f"'startDate':'{start_str}',"
            f"'endDate':'{end_str}',"
            f"'indexName':'{index_name}'}}"
        )
    }

    headers = {
        "Content-Type": "application/json; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": "https://www.niftyindices.com/reports/historical-data",
        "Origin": "https://www.niftyindices.com",
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.post(
        URL,
        headers=headers,
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    try:
        rows = response.json()
    except requests.exceptions.JSONDecodeError:
        raise ValueError(
            f"NIFTY returned non-JSON data for "
            f"{index_name}: {start_str} to {end_str}"
        )

    return pd.DataFrame(rows)

import time

def fetch_tri_history(index_name, start_date, end_date):
    """
    Download a long TRI history by automatically
    splitting it into <= 365-day requests.
    """

    start = pd.Timestamp(start_date)
    end = pd.Timestamp(end_date)

    chunks = []

    current_start = start

    while current_start <= end:

        current_end = min(
            current_start + pd.Timedelta(days=364),
            end
        )

        print(
            f"Downloading {index_name}: "
            f"{current_start.date()} → {current_end.date()}"
        )

        chunk = fetch_tri_chunk(
            index_name,
            current_start,
            current_end
        )

        chunks.append(chunk)

        current_start = current_end + pd.Timedelta(days=1)

        time.sleep(0.5)

    return pd.concat(chunks, ignore_index=True)

