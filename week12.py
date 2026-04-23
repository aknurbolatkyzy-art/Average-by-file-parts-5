
import numpy as np
from week9 import CSVChunkReader
from week10 import TypedChunkReader
from week11 import PrefixMeanCalculator


class MethodResult:
    def __init__(self, name: str, mean: float, rows: int):
        self.name = name
        self.mean = mean
        self.rows = rows


class ComparisonTable:

    def __init__(self):
        self._results: list[MethodResult] = []

    def add(self, result: MethodResult) -> None:
        self._results.append(result)

    def print_table(self) -> None:
        header = f"{'Метод':<20} {'Среднее':>15} {'Строк':>10}"
        sep = "-" * len(header)
        print(sep)
        print(header)
        print(sep)
        for r in self._results:
            print(f"{r.name:<20} {r.mean:>15.6f} {r.rows:>10}")
        print(sep)


def build_comparison(filepath: str, column: str) -> ComparisonTable:
    table = ComparisonTable()
    r1 = CSVChunkReader(filepath, column, chunk_size=2000)
    m1, c1 = r1.read_and_compute_mean()
    table.add(MethodResult("Чанки float64", m1, c1))
    r2 = TypedChunkReader(filepath, column, chunk_size=2000, dtype=np.float32)
    m2, c2 = r2.read_and_compute_mean()
    table.add(MethodResult("Чанки float32", m2, c2))
    r3 = PrefixMeanCalculator(filepath, column, prefix_rows=5000)
    table.add(MethodResult("Pandas prefix", r3.mean, r3.count))
    return table


if __name__ == "__main__":
    tbl = build_comparison("big.csv", "value")
    tbl.print_table()