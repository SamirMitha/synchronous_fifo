
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import Timer
import pyuvm
from pyuvm import *
from tb.env import FIFOEnv
from tb.seq import RandomSeq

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
