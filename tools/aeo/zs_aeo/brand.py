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
    ambiguous_name: bool = False  # the bare name belongs to someone else too (Braindead vs Brain Dead apparel):
                                  # only aliases and the domain count; the bare name is reported as weak

    def _rx(self, words, strict=True):
        parts = [re.escape(w).replace(r"\ ", r"[\s-]?") for w in words if w]
        if not strict:  # competitors: a host such as zapier.com still names the competitor
            return re.compile(r"(?<![\w])(?:" + "|".join(parts) + r")(?![\w])", re.I) if parts else None
        # No word character, dot, hyphen, slash or @ may touch an alias, so hosts such as
        # foo-zerosumsolutions.example or zerosumsolutions.ca never count as the brand name. A social handle
        # (@alias) and Markdown emphasis (_alias_) do count; an email (x@alias) and my_alias_notes do not.
        return re.compile(r"(?<![\w.@/-])_{0,2}@?(?:" + "|".join(parts) + r")_{0,2}(?![\w@/-]|\.\w)", re.I) if parts else None

    @property
    def strong(self):
        return self._rx(self.aliases if self.ambiguous_name else [self.name, *self.aliases])

    @property
    def named(self):
        """The name and every strong alias, whether or not the name is ambiguous. For denial detection only:
        "I don't know Braindead" is about us when the prompt asked about us."""
        return self._rx([self.name, *self.aliases])

    @property
    def weak(self):
        return self._rx([self.name, *self.weak_aliases] if self.ambiguous_name else self.weak_aliases)

    def competitor_patterns(self):
        return {n: self._rx([n, *a], strict=False) for n, a in self.competitors.items()}


def _flag(v) -> bool:
    return v.strip().lower() in ("true", "1", "yes") if isinstance(v, str) else bool(v)


def load_brand(path: str) -> Brand:
    with open(path) as f:
        d = json.load(f)
    return Brand(name=d["name"], domain=d["domain"].lower(), aliases=d.get("aliases", []),
                 weak_aliases=d.get("weak_aliases", []), competitors=d.get("competitors", {}),
                 ambiguous_name=_flag(d.get("ambiguous_name", False)))
