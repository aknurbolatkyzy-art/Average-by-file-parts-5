import numpy as np
class ChunkAccumulator:
    """Накапливает сумму и счётчик строк для вычисления среднего."""

    def __init__(self):
        self._total_sum: np.float64 = np.float64(0.0)
        self._count: int = 0

    def update(self, chunk: np.ndarray) -> None:
        self._total_sum += chunk.sum()
        self._count += len(chunk)

    @property
    def mean(self) -> float:
        if self._count == 0:
            raise ValueError("Нет данных для вычисления среднего")
        return float(self._total_sum / self._count)

    @property
    def count(self) -> int:
        return self._count

    def reset(self) -> None:
        self._total_sum = np.float64(0.0)
        self._count = 0
class CSVChunkReader:
    def __init__(self, filepath: str = 'big.csv', column: str = 'x', chunk_size: int = 2000):
        self.filepath = filepath
        self.column = column
        self.chunk_size = chunk_size

    def read_and_compute_mean(self) -> tuple[float, int]:
        accumulator = ChunkAccumulator()
        with open(self.filepath, 'r') as f:
            header = f.readline().strip().split(',')
            col_idx = header.index(self.column)
            buffer = []
            for line in f:
                val = line.strip().split(',')[col_idx]
                buffer.append(float(val))
                if len(buffer) >= self.chunk_size:
                    accumulator.update(np.array(buffer, dtype=np.float64))
                    buffer = []
            if buffer:
                accumulator.update(np.array(buffer, dtype=np.float64))
        return accumulator.mean, accumulator.count
if __name__ == "__main__":
    reader = CSVChunkReader('big.csv', column='x', chunk_size=2000)
    mean_val, total = reader.read_and_compute_mean()
    print(f"[Задание 9] Среднее (float64, чанки по 2000): {mean_val:.6f}")
    print(f"            Обработано строк               : {total}")