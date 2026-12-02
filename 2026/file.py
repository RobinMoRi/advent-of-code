class FileReader:
    def read(self, path: str) -> list[str]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        text = text.split("\n")
        return list(filter(lambda n: n != "", text))
