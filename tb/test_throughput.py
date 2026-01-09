
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import Timer
import pyuvm
from pyuvm import *
from tb.env import FIFOEnv
from tb.seq import FillSeq, ReadWriteSeq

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
