
class Package:

    def __init__(self, data):
        self._data = data

    @property
    def name(self):
        return self._data.get("Package")

    @property
    def version(self):
        return self._data.get("Version")

    @property
    def architecture(self):
        return self._data.get("Architecture")

    @property
    def description(self):
        return self._data.get("Description")

    @property
    def maintainer(self):
        return self._data.get("Maintainer")

    @property
    def depends(self):
        return self._data.get("Depends")

    @property
    def filename(self):
        return self._data.get("Filename")

    @property
    def size(self):
        return self._data.get("Size")

    @property
    def sha256(self):
        return self._data.get("SHA256")

    def dict(self):
        return self._data.copy()

    def get(self, key, default=None):
        return self._data.get(key, default)

    def __getitem__(self, key):
        return self._data[key]

    def __contains__(self, key):
        return key in self._data

    def __repr__(self):
        return f"Package({self.name!r}, version={self.version!r})"

