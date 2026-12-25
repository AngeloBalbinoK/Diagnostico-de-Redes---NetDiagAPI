import socket
import time
import requests


def check_host(host: str, port: int = 443, timeout: float = 5.0) -> dict:
    cleaned_host = host.strip().replace("https://", "").replace("http://", "").split("/")[0]

    result = {
        "host": cleaned_host,
        "port": port,
        "ip": None,
        "dns_ms": None,
        "tcp_open": False,
        "http_status": None,
        "http_latency_ms": None,
        "status": "DOWN",
        "error": None,
    }

    # 1. Resolucao DNS
    dns_start = time.perf_counter()
    try:
        ip_address = socket.gethostbyname(cleaned_host)
        result["ip"] = ip_address
        result["dns_ms"] = round((time.perf_counter() - dns_start) * 1000, 2)
    except socket.gaierror as exc:
        result["error"] = f"Falha no DNS: {exc}"
        return result

    # 2. Teste de conexao TCP
    try:
        with socket.create_connection((ip_address, port), timeout=timeout):
            result["tcp_open"] = True
    except OSError as exc:
        result["error"] = f"Falha no TCP (porta {port}): {exc}"
        return result

    # 3. Requisicao HTTP/HTTPS
    scheme = "https" if port == 443 else "http"
    url = f"{scheme}://{cleaned_host}:{port}" if port not in (80, 443) else f"{scheme}://{cleaned_host}"

    http_start = time.perf_counter()
    try:
        response = requests.get(url, timeout=timeout, allow_redirects=True)
        result["http_status"] = response.status_code
        result["http_latency_ms"] = round((time.perf_counter() - http_start) * 1000, 2)
        result["status"] = "UP" if response.status_code < 500 else "DEGRADED"
    except requests.RequestException as exc:
        result["http_latency_ms"] = round((time.perf_counter() - http_start) * 1000, 2)
        result["error"] = f"Falha no HTTP: {exc}"
        result["status"] = "DEGRADED"

    return result
