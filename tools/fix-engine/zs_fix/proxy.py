"""The public-only proxy for the preview and explore browsers: the one in tools/a11y-audit (zs_a11y.proxy), so both
tools share a single copy. Every request a page makes is resolved there and goes only to public addresses on ports
80 and 443; plain HTTP is one request per connection so each one is checked."""
import os
import sys

_A11Y = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "a11y-audit")
if _A11Y not in sys.path:
    sys.path.insert(0, _A11Y)

from zs_a11y.proxy import ALLOWED_PORTS, PublicOnlyProxy, check, one_request  # noqa: E402,F401
