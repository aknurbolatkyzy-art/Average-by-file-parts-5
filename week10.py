
import numpy as np
from week9 import CSVChunkReader, ChunkAccumulator
class TypedChunkReader(CSVChunkReader):
    def __init__(self, filepath='big.csv', column='x', chunk_size=2000, dtype=np.float64):
        super().__init__(filepath, column, chunk_size)
        self.dtype = dtype

    def read_and_compute_mean(self) -> tuple[float, int]:
        accumulator = ChunkAccumulator()
        with open(self.filepath, 'r') as f:
            header = f.readline().strip().split(',')
            col_idx = header.index(self.column)
            buffer = []
            for line in f:
                buffer.append(float(line.strip().split(',')[col_idx]))
                if len(buffer) >= self.chunk_size:
                    accumulator.update(np.array(buffer, dtype=self.dtype))
                    buffer = []
            if buffer:
                accumulator.update(np.array(buffer, dtype=self.dtype))
        return accumulator.mean, accumulator.count


class PrecisionComparator:

    def __init__(self, filepath='big.csv', column='x', chunk_size=2000):
        self.reader64 = TypedChunkReader(filepath, column, chunk_size, np.float64)
        self.reader32 = TypedChunkReader(filepath, column, chunk_size, np.float32)

    def compare(self) -> dict:
        mean64, count = self.reader64.read_and_compute_mean()
        mean32, _     = self.reader32.read_and_compute_mean()
        return {
            'float64':  mean64,
            'float32':  mean32,
            'abs_diff': abs(mean64 - mean32),
            'rows':     count,
        }


if __name__ == "__main__":
    comp = PrecisionComparator('big.csv', column='x', chunk_size=2000)
    r = comp.compare()
    print(f"[Задание 10] float64 среднее : {r['float64']:.8f}")
    print(f"             float32 среднее : {r['float32']:.8f}")
    print(f"             Разница         : {r['abs_diff']:.2e}")
    print(f"             Обработано строк: {r['rows']}")