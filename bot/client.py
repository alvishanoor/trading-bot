import hmac
import hashlib
import time
import logging
import requests
from urllib.parse import urlencode

logger = logging.getLogger(__name__)

BASE_URL = "https://demo-fapi.binance.com"


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
        })

    def _get_server_time(self) -> int:
        try:
            r = requests.get(BASE_URL + "/fapi/v1/time", timeout=5)
            return r.json()["serverTime"]
        except Exception:
            return int(time.time() * 1000)

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = self._get_server_time()
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method: str, endpoint: str, params: dict = None):
        url = BASE_URL + endpoint
        params = params or {}
        params = self._sign(params)

        logger.info("REQUEST %s %s | params=%s", method, endpoint,
                    {k: v for k, v in params.items() if k != "signature"})
        try:
            if method == "POST":
                response = self.session.post(url, data=params, timeout=10)
            else:
                response = self.session.get(url, params=params, timeout=10)

            logger.info("RESPONSE %s | status=%s", endpoint, response.status_code)
            response.raise_for_status()
            data = response.json()
            logger.debug("BODY: %s", data)
            return data

        except requests.exceptions.ConnectionError as e:
            logger.error("Network error: %s", e)
            raise
        except requests.exceptions.HTTPError:
            try:
                body = response.json()
            except Exception:
                body = response.text
            logger.error("API error: status=%s body=%s", response.status_code, body)
            raise BinanceAPIError(response.status_code, body)

    def new_order(self, **kwargs) -> dict:
        return self._request("POST", "/fapi/v1/order", params=kwargs)


class BinanceAPIError(Exception):
    def __init__(self, status_code, body):
        self.status_code = status_code
        self.body = body
        code = body.get("code", "?") if isinstance(body, dict) else "?"
        msg = body.get("msg", str(body)) if isinstance(body, dict) else str(body)
        super().__init__(f"Binance API Error {status_code} (code={code}): {msg}")