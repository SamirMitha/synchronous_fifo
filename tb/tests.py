
import cocotb
from cocotb.clock import Clock
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import Timer
from pyuvm import *
import pyuvm
from tb.env import FIFOEnv
from tb.seq import RandomSeq, FillSeq, EmptySeq, ReadWriteSeq

@pyuvm.test()
class FIFOTest(uvm_test):
    def build_phase(self):
        self.env = FIFOEnv.create("env", self)

    def start_of_simulation_phase(self):
        self.cdb_set("BFM", cocotb.top)

    async def run_phase(self):
        self.raise_objection()
        cocotb.start_soon(Clock(cocotb.top.clk, 10, units="ns").start())
        
        seq = RandomSeq("random_seq")
        seq.bfm = cocotb.top
        await seq.start(self.env.sequencer)
        
        await Timer(100, units="ns")
        self.drop_objection()

@pyuvm.test()
class FillEmptyTest(uvm_test):
    def build_phase(self):
        self.env = FIFOEnv.create("env", self)

    def start_of_simulation_phase(self):
        self.cdb_set("BFM", cocotb.top)

    async def run_phase(self):
        self.raise_objection()
        cocotb.start_soon(Clock(cocotb.top.clk, 10, units="ns").start())
        
        # Fill
        fill_seq = FillSeq("fill_seq")
        fill_seq.bfm = cocotb.top
        await fill_seq.start(self.env.sequencer)
        
        # Empty
        empty_seq = EmptySeq("empty_seq")
        empty_seq.bfm = cocotb.top
        await empty_seq.start(self.env.sequencer)

        # Fill again
        fill_seq_2 = FillSeq("fill_seq_2")
        fill_seq_2.bfm = cocotb.top
        await fill_seq_2.start(self.env.sequencer)
        
        await Timer(100, units="ns")
        self.drop_objection()

@pyuvm.test()
class FullThroughputTest(uvm_test):
    def build_phase(self):
        self.env = FIFOEnv.create("env", self)

    def start_of_simulation_phase(self):
        self.cdb_set("BFM", cocotb.top)

    async def run_phase(self):
        self.raise_objection()
        cocotb.start_soon(Clock(cocotb.top.clk, 10, units="ns").start())
        
        # Fill
        fill_seq = FillSeq("fill_seq")
        fill_seq.bfm = cocotb.top
        await fill_seq.start(self.env.sequencer)
        
        # Read/Write while full
        rw_seq = ReadWriteSeq("rw_seq")
        rw_seq.bfm = cocotb.top
        await rw_seq.start(self.env.sequencer)
        
        await Timer(100, units="ns")
        self.drop_objection()
