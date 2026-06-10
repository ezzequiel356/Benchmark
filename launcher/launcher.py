import asyncio
import aiohttp
import csv
from datetime import datetime, timezone

URL = "http://localhost:8080/api/benchmark"
TEST_ID = "benchmark-api4-10000-001"
TOTAL_REQUESTS = 10000
CONCURRENCY = 100
CSV_FILE = "benchmark_results-01.csv"

HEADERS = [
    "test_id", "request_id", "value", "description",
    "sent_at", "received_at", "client_elapsed_ms",
    "status_code", "status", "service_instance", "error"
]

async def send_request(session, i):
    request_id = f"REQ-{i:06d}"
    sent_at = datetime.now(timezone.utc).isoformat()
    payload = {
        "test_id": TEST_ID,
        "request_id": request_id,
        "value": i,
        "description": "registro de prueba",
        "sent_at": sent_at
    }
    try:
        async with session.post(URL, json=payload) as resp:
            received_at = datetime.now(timezone.utc).isoformat()
            sent_dt = datetime.fromisoformat(sent_at)
            recv_dt = datetime.fromisoformat(received_at)
            elapsed = int((recv_dt - sent_dt).total_seconds() * 1000)
            status_code = resp.status
            try:
                body = await resp.json(content_type=None)
                return {
                    "test_id": body.get("test_id", TEST_ID),
                    "request_id": body.get("request_id", request_id),
                    "value": body.get("value", i),
                    "description": body.get("description", ""),
                    "sent_at": sent_at,
                    "received_at": received_at,
                    "client_elapsed_ms": elapsed,
                    "status_code": status_code,
                    "status": body.get("status", "ok"),
                    "service_instance": body.get("service_instance", ""),
                    "error": ""
                }
            except Exception as e:
                text = await resp.text()
                return {
                    "test_id": TEST_ID,
                    "request_id": request_id,
                    "value": i,
                    "description": "registro de prueba",
                    "sent_at": sent_at,
                    "received_at": received_at,
                    "client_elapsed_ms": elapsed,
                    "status_code": status_code,
                    "status": "error",
                    "service_instance": "",
                    "error": text[:200]
                }
    except Exception as e:
        received_at = datetime.now(timezone.utc).isoformat()
        sent_dt = datetime.fromisoformat(sent_at)
        recv_dt = datetime.fromisoformat(received_at)
        elapsed = int((recv_dt - sent_dt).total_seconds() * 1000)
        return {
            "test_id": TEST_ID,
            "request_id": request_id,
            "value": i,
            "description": "registro de prueba",
            "sent_at": sent_at,
            "received_at": received_at,
            "client_elapsed_ms": elapsed,
            "status_code": 0,
            "status": "error",
            "service_instance": "",
            "error": str(e)
        }

async def main():
    total_ciclos = TOTAL_REQUESTS // CONCURRENCY
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()

        async with aiohttp.ClientSession() as session:
            for ciclo in range(total_ciclos):
                start_i = ciclo * CONCURRENCY + 1
                tasks = [send_request(session, start_i + j) for j in range(CONCURRENCY)]
                results = await asyncio.gather(*tasks)
                for row in results:
                    writer.writerow(row)
                print(f"Ciclo {ciclo + 1}/{total_ciclos} completado")

    print(f"Listo. Resultados en {CSV_FILE}")

if __name__ == "__main__":
    asyncio.run(main())
