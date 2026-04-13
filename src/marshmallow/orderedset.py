# OrderedSet
# Copyright (c) 2009 Raymond Hettinger
#
# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation files
# (the "Software"), to deal in the Software without restriction,
# including without limitation the rights to use, copy, modify, merge,
# publish, distribute, sublicense, and/or sell copies of the Software,
# and to permit persons to whom the Software is furnished to do so,
# subject to the following conditions:
#
#     The above copyright notice and this permission notice shall be
#     included in all copies or substantial portions of the Software.
#
#     THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
#     EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
#     OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
#     NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
#     HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
#     WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
#     FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
#     OTHER DEALINGS IN THE SOFTWARE.
from collections.abc import MutableSet

# Node index constants for the doubly-linked list structure.
# Each node is a list: [key, next, prev]
_KEY = 0
_NEXT = 1
_PREV = 2


class OrderedSet(MutableSet):  # noqa: PLW1641
    def __init__(self, iterable=None):
        self.end = end = []
        end += [None, end, end]  # sentinel node for doubly linked list
        self.map = {}  # key --> [key, prev, next]
        if iterable is not None:
            self |= iterable

    def __len__(self):
        return len(self.map)

    def __contains__(self, key):
        return key in self.map

    def add(self, key):
        if key not in self.map:
            end = self.end
            curr = end[_PREV]
            curr[_NEXT] = self.map[key] = end[_PREV] = [key, end, curr]

    def discard(self, key):
        if key in self.map:
            key, prev, next = self.map.pop(key)  # noqa: A001
            prev[2] = next
            next[1] = prev

    def __iter__(self):
        end = self.end
        curr = end[_NEXT]
        while curr is not end:
            yield curr[_KEY]
            curr = curr[_NEXT]

    def __reversed__(self):
        end = self.end
        curr = end[_PREV]
        while curr is not end:
            yield curr[_KEY]
            curr = curr[_PREV]

    def pop(self, last=True):
        if not self:
            raise KeyError("set is empty")
        key = self.end[_PREV][_KEY] if last else self.end[_NEXT][_KEY]
        self.discard(key)
        return key

    def __repr__(self):
        if not self:
            return f"{self.__class__.__name__}()"
        return f"{self.__class__.__name__}({list(self)!r})"

    def __eq__(self, other):
        if isinstance(other, OrderedSet):
            return len(self) == len(other) and list(self) == list(other)
        return set(self) == set(other)


class SortedOrderedSet(OrderedSet):
    """An OrderedSet variant that iterates elements in sorted order.

    Useful for schemas that need deterministic, alphabetically-ordered
    field output regardless of declaration order.
    """

    def __iter__(self):
        return iter(sorted(super().__iter__()))

    def __reversed__(self):
        return iter(sorted(super().__iter__(), reverse=True))


if __name__ == "__main__":
    s = OrderedSet("abracadaba")
    t = OrderedSet("simsalabim")
    print(s | t)
    print(s & t)
    print(s - t)
