
from pyuvm import *
from cocotb.triggers import RisingEdge, ReadOnly
from tb.seq import FIFOItem

class FIFOMonitor(uvm_monitor):
    def build_phase(self):
        self.ap = uvm_analysis_port("ap", self)

    async def run_phase(self):
        self.bfm = self.cdb_get("BFM")
        while True:
            await RisingEdge(self.bfm.clk)
            await ReadOnly()
            
            item = FIFOItem("mon_item")
            item.rst_n = int(self.bfm.rst_n.value)
            item.wr_en = int(self.bfm.wr_en.value)
            item.rd_en = int(self.bfm.rd_en.value)
            item.wdata = int(self.bfm.wdata.value)
            
            item.full = int(self.bfm.full.value)
            item.empty = int(self.bfm.empty.value)
            item.rdata = int(self.bfm.rdata.value)

            self.ap.write(item)
