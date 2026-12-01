class DynamicArray:
    """Динамический массив: при заполнении увеличивает ёмкость в 2 раза."""

    def __init__(self):
        self._capacity = 4
        self._size = 0
        self._data = [None] * self._capacity

    def __len__(self):
        return self._size

    def _check_index(self, index):
        if not 0 <= index < self._size:
            raise IndexError("index out of range")

    def _grow(self):
        self._capacity *= 2
        new_data = [None] * self._capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data

    def append(self, value):
        if self._size == self._capacity:
            self._grow()
        self._data[self._size] = value
        self._size += 1

    def insert(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError("index out of range")
        if self._size == self._capacity:
            self._grow()
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def remove_at(self, index):
        self._check_index(index)
        value = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return value

    def __getitem__(self, index):
        self._check_index(index)
        return self._data[index]

    def __setitem__(self, index, value):
        self._check_index(index)
        self._data[index] = value

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]
