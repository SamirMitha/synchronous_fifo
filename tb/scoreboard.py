
from pyuvm import *
from collections import deque

class FIFOScoreboard(uvm_component):
    def __init__(self, name, parent):
        super().__init__(name, parent)

    def build_phase(self):
        self.fifo_in = uvm_tlm_analysis_fifo("fifo_in", self)
        self.analysis_export = self.fifo_in.analysis_export
        
        self.model = deque()
        self.max_depth = 16
        
        # We need to track the "pending read" because rdata has 1 cycle latency
        self.pending_read_valid = False
        self.pending_read_data = 0

    async def run_phase(self):
        while True:
            item = await self.fifo_in.get()

            gui_model_count_pre = len(self.model)
            pre_full = (gui_model_count_pre == self.max_depth)
            pre_empty = (gui_model_count_pre == 0)
            
            # --- Handle Reset ---
            if item.rst_n == 0:
                self.model.clear()
                self.pending_read_valid = False
                # Do not check flags during reset as they might be transitioning
                continue

            # --- Check Read Data (Latency Handling) ---
            if self.pending_read_valid:
                if item.rdata != self.pending_read_data:
                     self.logger.error(f"Data Mismatch! Expected {self.pending_read_data:02x}, Got {item.rdata:02x}")
                else:
                     self.logger.info(f"Match: {item.rdata:02x}")
            
            # --- Check Flags (Pre-Operation) ---
            # In a synchronous FIFO, the flags sampled at the clock edge reflect 
            # the state BEFORE the write/read occurs.
            
            if item.full != pre_full:
                 self.uvm_report_error("Scoreboard", f"Full flag mismatch! (Count {gui_model_count_pre}) RTL={item.full} Model={pre_full}")
            if item.empty != pre_empty:
                 self.uvm_report_error("Scoreboard", f"Empty flag mismatch! (Count {gui_model_count_pre}) RTL={item.empty} Model={pre_empty}")

            # --- Apply Operations ---
            wr_success = False
            rd_success = False
            
            # Write
            if item.wr_en and not pre_full:
                self.model.append(item.wdata)
                wr_success = True
            
            # Read
            if item.rd_en and not pre_empty:
                val = self.model.popleft()
                self.pending_read_valid = True
                self.pending_read_data = val
                rd_success = True
            else:
                self.pending_read_valid = False
