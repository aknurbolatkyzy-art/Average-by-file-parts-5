import numpy as np
import matplotlib.pyplot as plt


class ChunkAccumulator:
    def __init__(self):
        self.total = 0.0
        self.count = 0

    def update(self, chunk: np.ndarray):
        self.total += chunk.sum()
        self.count += len(chunk)

    @property
    def mean(self):
        return self.total / self.count if self.count else 0.0


class RunningMeanTracker:
    def __init__(self):
        self.acc = ChunkAccumulator()
        self.steps = []
        self.means = []

    def update(self, chunk: np.ndarray):
        self.acc.update(chunk)
        self.steps.append(self.acc.count)
        self.means.append(self.acc.mean)


class CSVReader:
    def __init__(self, filepath, column, chunk_size=2000):
        self.filepath = filepath
        self.column = column
        self.chunk_size = chunk_size

    def read(self):
        tracker = RunningMeanTracker()

        with open(self.filepath, "r") as f:
            header = f.readline().strip().split(",")
            col_idx = header.index(self.column)

            buffer = []

            for line in f:
                buffer.append(float(line.strip().split(",")[col_idx]))

                if len(buffer) >= self.chunk_size:
                    tracker.update(np.array(buffer, dtype=np.float64))
                    buffer = []

            if buffer:
                tracker.update(np.array(buffer, dtype=np.float64))

        return tracker


class RunningMeanPlotter:
    def __init__(self, reader: CSVReader):
        self.reader = reader

    def plot(self, save_path="running_mean.png"):
        tracker = self.reader.read()

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(tracker.steps, tracker.means)
        ax.axhline(tracker.means[-1], linestyle="--")

        ax.set_title("Running Mean")
        ax.set_xlabel("Rows")
        ax.set_ylabel("Mean")

        plt.tight_layout()
        plt.savefig(save_path)

        return save_path


if __name__ == "__main__":
    reader = CSVReader("big.csv", "x", 2000)
    plotter = RunningMeanPlotter(reader)

    path = plotter.plot()
    print("Saved:", path)