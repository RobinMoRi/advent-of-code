class FileReader:
    def read(self, path: str) -> list[str]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        return text.split("\n")
