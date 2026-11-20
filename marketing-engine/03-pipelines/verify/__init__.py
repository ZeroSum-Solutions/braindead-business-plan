"""Load verifier modules from current source, never timestamp-based bytecode."""
import sys
from importlib.machinery import FileFinder, SOURCE_SUFFIXES, SourceFileLoader


class _SourceLoader(SourceFileLoader):
    def get_code(self, fullname):
        return compile(self.get_data(self.path), self.path, "exec", dont_inherit=True)


# Scope the source-only loader to this package, including helpers imported by checks.
for _directory in __path__:
    sys.path_importer_cache[_directory] = FileFinder(_directory, (_SourceLoader, SOURCE_SUFFIXES))
