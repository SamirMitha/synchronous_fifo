
from pyuvm import *
import random

# Transactions
class FIFOItem(uvm_sequence_item):
    def __init__(self, name="FIFOItem"):
        super().__init__(name)
        self.wr_en = 0
        self.wdata = 0
        self.rd_en = 0
        self.rdata = 0
        self.full = 0
        self.empty = 1
        self.rst_n = 1

    def __str__(self):
        return f"rst_n={self.rst_n} wr_en={self.wr_en} wdata={self.wdata:02x} rd_en={self.rd_en} rdata={self.rdata:02x} full={self.full} empty={self.empty}"

# Sequence to drive random stimulus
class RandomSeq(uvm_sequence):
    async def body(self):
        for _ in range(500):
            item = FIFOItem("fifo_item")
            await self.start_item(item)
            item.wr_en = random.choice([0, 1])
            item.rd_en = random.choice([0, 1])
            item.wdata = random.randint(0, 255)
            await self.finish_item(item)

class FillSeq(uvm_sequence):
    def __init__(self, name="FillSeq", depth=16):
        super().__init__(name)
        self.depth = depth

    async def body(self):
        for i in range(self.depth):
            item = FIFOItem("fill_item")
            await self.start_item(item)
            item.wr_en = 1
            item.rd_en = 0
            item.wdata = i & 0xFF # distinct patterns
            await self.finish_item(item)

class EmptySeq(uvm_sequence):
    def __init__(self, name="EmptySeq", depth=16):
        super().__init__(name)
        self.depth = depth

    async def body(self):
        for _ in range(self.depth):
            item = FIFOItem("empty_item")
            await self.start_item(item)
            item.wr_en = 0
            item.rd_en = 1
            await self.finish_item(item)

class ReadWriteSeq(uvm_sequence):
    def __init__(self, name="ReadWriteSeq", iterations=50):
        super().__init__(name)
        self.iterations = iterations

    async def body(self):
        for i in range(self.iterations):
            item = FIFOItem("rw_item")
            await self.start_item(item)
            item.wr_en = 1
            item.rd_en = 1
            item.wdata = random.randint(0, 255)
            await self.finish_item(item)
