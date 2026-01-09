
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import Timer
import pyuvm
from pyuvm import *
from tb.env import FIFOEnv
from tb.seq import FillSeq, EmptySeq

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
