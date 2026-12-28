"""Run the Kaggle CLI with a proxy-injected token (skips local token introspection)."""
import os, sys
os.environ.setdefault("KAGGLE_API_TOKEN", "proxy-injected")
os.environ.setdefault("REQUESTS_CA_BUNDLE", "/root/.ccr/ca-bundle.crt")
from kaggle.api.kaggle_api_extended import KaggleApi
import inspect
_USER = os.environ.get("KAGGLE_USERNAME", "tarunyasagar")
try:   # kaggle >= 2.2 unpacks (username, expires_at) from _introspect_token; older versions take the username alone
    _pair = "username, expires_at" in inspect.getsource(KaggleApi._authenticate_with_access_token)
except (AttributeError, OSError, TypeError):
    _pair = False
KaggleApi._introspect_token = (lambda self, tok: (_USER, None)) if _pair else (lambda self, tok: _USER)

# `kernels output` lists files 20 per call, back to back, and gives up on the first 429 (Dec 2026: hours of 429s).
# Ask for 100 per page and back off on 429, honouring Retry-After; files already on disk are not fetched again.
import time
from requests.exceptions import HTTPError
_orig_output = KaggleApi.kernels_output
def _kernels_output(self, *args, **kw):
    kw["page_size"] = max(kw.get("page_size") or 20, 100)
    for n in range(int(os.environ.get("KAGGLE_429_TRIES", "8"))):
        try:
            return _orig_output(self, *args, **kw)
        except HTTPError as e:
            if e.response is None or e.response.status_code != 429: raise
            wait = max(int(e.response.headers.get("Retry-After", "5") or 5), min(600, 30 * 2 ** n))
            print(f"kaggle 429 on kernels output; waiting {wait}s", file=sys.stderr, flush=True); time.sleep(wait)
    return _orig_output(self, *args, **kw)
KaggleApi.kernels_output = _kernels_output
from kaggle.cli import main
sys.exit(main())
