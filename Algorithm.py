import time
import statistics as st


class Algorithm:
    def __init__(self, func, name=None, repeats=10):
        if not callable(func):
            raise TypeError(f"Ожидалась вызываемая функция, получено {type(func)}")
        self.func = func
        self.name = name or getattr(func, "__name__", repr(func))
        self.repeats = repeats

    def __call__(self, graph):
        return self.func(graph)

    def get_avg_execute_time(self, graph):
        times = []
        for _ in range(self.repeats):
            start = time.perf_counter()
            self.func(graph)
            end = time.perf_counter()
            times.append(end - start)
        return st.mean(times)

    def __repr__(self):
        return f"Algorithm(name={self.name!r}, repeats={self.repeats})"