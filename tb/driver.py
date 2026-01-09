
from pyuvm import *
from cocotb.triggers import RisingEdge

class FIFODriver(uvm_driver):
    def build_phase(self):
        self.ap = uvm_analysis_port("ap", self)

    async def run_phase(self):
        self.bfm = self.cdb_get("BFM")

        # Initial Reset
        self.bfm.rst_n.value = 0
        self.bfm.wr_en.value = 0
        self.bfm.rd_en.value = 0
        self.bfm.wdata.value = 0
        await RisingEdge(self.bfm.clk)
        await RisingEdge(self.bfm.clk)
        self.bfm.rst_n.value = 1
        
        while True:
            self.bfm.wr_en.value = 0
            self.bfm.rd_en.value = 0
            item = await self.seq_item_port.get_next_item()
            
            # Drive Signals
            self.bfm.wr_en.value = item.wr_en
            self.bfm.rd_en.value = item.rd_en
            self.bfm.wdata.value = item.wdata
            
            await RisingEdge(self.bfm.clk)
            self.seq_item_port.item_done()
