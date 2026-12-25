
import platform
from pathlib import Path
from email.parser import Parser

from .package import Package


class Packages:

    @classmethod
    def Parseapt(cls, release, use_all_binary=False):
        instance = cls.__new__(cls)

        instance.release = Path(release)
        instance.packages = []
        instance.architecture = platform.machine()

        instance.load(use_all_binary)

        return instance

    def load(self, use_all_binary=False):
        base = self.release.parent

        if use_all_binary:
            indexes = base.glob("**/binary-*/Packages")
        else:
            indexes = base.glob(
                f"**/binary-{self.architecture}/Packages"
            )

        for index in indexes:
            content = index.read_text(encoding="utf-8")

            for entry in content.strip().split("\n\n"):
                if not entry.strip():
                    continue

                data = dict(
                    Parser().parsestr(entry).items()
                )

                self.packages.append(Package(data))

    def get(self, name):
        """Obtém um pacote pelo nome exato."""
        return next(
            (pkg for pkg in self.packages if pkg.name == name),
            None
        )

    def search(self, name):
        """Pesquisa pacotes pelo nome."""
        name = name.lower()

        return [
            pkg for pkg in self.packages
            if name in (pkg.name or "").lower()
        ]

    def filter(self, **kwargs):
        """Filtra pacotes por seus campos."""
        return [
            pkg for pkg in self.packages
            if all(
                pkg.dict().get(key) == value
                for key, value in kwargs.items()
            )
        ]

    @property
    def get_list(self):
        return self.packages

    def __len__(self):
        return len(self.packages)

