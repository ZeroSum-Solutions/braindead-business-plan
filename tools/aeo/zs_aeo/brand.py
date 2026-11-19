"""Brand configuration: domain, aliases, competitors. Loaded from a JSON file in configs/."""
import json
import re
from dataclasses import dataclass, field


@dataclass
class Brand:
    name: str
    domain: str
    aliases: list = field(default_factory=list)       # strong: counts as a brand mention
    weak_aliases: list = field(default_factory=list)  # loose: reported apart, never counted (e.g. "zero sum")
    competitors: dict = field(default_factory=dict)   # name -> [aliases]

    def _rx(self, words):
        parts = [re.escape(w).replace(r"\ ", r"[\s-]?") for w in words if w]
        return re.compile(r"(?<![\w])(?:" + "|".join(parts) + r")(?![\w])", re.I) if parts else None

    @property
    def strong(self):
        return self._rx([self.name, *self.aliases])

    @property
    def weak(self):
        return self._rx(self.weak_aliases)

    def competitor_patterns(self):
        return {n: self._rx([n, *a]) for n, a in self.competitors.items()}


def load_brand(path: str) -> Brand:
    with open(path) as f:
        d = json.load(f)
    return Brand(name=d["name"], domain=d["domain"].lower(), aliases=d.get("aliases", []),
                 weak_aliases=d.get("weak_aliases", []), competitors=d.get("competitors", {}))
