
import pandas as pd
class PrefixMeanCalculator:
    def __init__(self, filepath='big.csv', column='x', prefix_rows=5000):
        self.filepath    = filepath
        self.column      = column
        self.prefix_rows = prefix_rows
        self._df         = None

    def _load(self) -> None:
        self._df = pd.read_csv(self.filepath, nrows=self.prefix_rows)

    @property
    def mean(self) -> float:
        if self._df is None:
            self._load()
        return float(self._df[self.column].mean())

    @property
    def std(self) -> float:
        if self._df is None:
            self._load()
        return float(self._df[self.column].std())

    @property
    def count(self) -> int:
        if self._df is None:
            self._load()
        return len(self._df)


if __name__ == "__main__":
    calc = PrefixMeanCalculator('big.csv', column='x', prefix_rows=5000)
    print(f"[Задание 11] Pandas prefix среднее (5000 строк): {calc.mean:.6f}")
    print(f"             Стд. отклонение                   : {calc.std:.6f}")
    print(f"             Обработано строк                  : {calc.count}")