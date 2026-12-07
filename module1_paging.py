import json  # Needed to read the JSON input files

class TLB:
    def __init__(self, size):
        self.size = size
        self.entries = {} # Dictionary acting as our TLB cache {VPN: PFN}
        self.hits = 0
        self.misses = 0

    def lookup(self, vpn):
        if vpn in self.entries:
            self.hits += 1
            return self.entries[vpn]
        else:
            self.misses += 1
            return None

    def add_entry(self, vpn, pfn):
        # Simple FIFO eviction if TLB is full for now
        if len(self.entries) >= self.size:
            # Remove the first item added (FIFO)
            first_key = next(iter(self.entries))
            del self.entries[first_key]
        
        self.entries[vpn] = pfn

class PageTable:
    def __init__(self):
        # A simple dictionary where {VPN: PFN}
        self.table = {}
        self.page_faults = 0

    def lookup(self, vpn):
        return self.table.get(vpn, None)
        
    def add_mapping(self, vpn, pfn):
        self.table[vpn] = pfn

def translate_address(virtual_address, page_size, tlb, page_table):
    """
    Translates a virtual address to a physical address.
    Uses bitwise shifting for speed and accuracy.
    """
    # Calculate how many bits are needed for the offset
    offset_bits = page_size.bit_length() - 1
    
    # 1. Extract Offset and VPN using bitwise operations
    offset_mask = (1 << offset_bits) - 1
    offset = virtual_address & offset_mask
    vpn = virtual_address >> offset_bits

    print(f"\n--- Translating VA: {virtual_address} (Binary: {bin(virtual_address)}) ---")
    print(f"VPN: {vpn}, Offset: {offset}")

    # 2. Check TLB
    pfn = tlb.lookup(vpn)
    
    if pfn is not None:
        print(f"[TLB HIT] Found PFN {pfn} in TLB.")
    else:
        print(f"[TLB MISS] VPN {vpn} not in TLB. Checking Page Table...")
        
        # 3. Check Page Table
        pfn = page_table.lookup(vpn)
        
        if pfn is not None:
            print(f"[PAGE TABLE HIT] Found PFN {pfn} in Page Table. Updating TLB.")
            tlb.add_entry(vpn, pfn)
        else:
            print(f"[PAGE FAULT] VPN {vpn} is not in memory!")
            # Note: For Module 1, we just log the fault. 
            # Module 2 (Page Replacement) would handle bringing it into memory here.
            page_table.page_faults += 1
            return None # Cannot translate if it's a fault

    # 4. Form Physical Address
    physical_address = (pfn << offset_bits) | offset
    print(f"PFN: {pfn} -> Physical Address: {physical_address} (Binary: {bin(physical_address)})")
    
    return physical_address

def run_simulation_from_file(filename):
    print(f"Loading data from {filename}...")
    
    # 1. Open and read the JSON file
    with open(filename, 'r') as file:
        data = json.load(file)
    
    # 2. Extract parameters
    page_size = data["page_size"]
    tlb_size = data["tlb_size"]
    
    # 3. Initialize our classes
    my_tlb = TLB(size=tlb_size)
    my_page_table = PageTable()
    
    # 4. Load the Page Table (converting JSON string keys back to integers)
    for vpn_str, pfn in data["page_table_mappings"].items():
        my_page_table.add_mapping(int(vpn_str), pfn)
        
    # 5. Run through the list of addresses
    for va in data["virtual_addresses"]:
        translate_address(va, page_size, my_tlb, my_page_table)
        
    # 6. Print stats
    print("\n=== SIMULATION COMPLETE ===")
    print(f"TLB Hits: {my_tlb.hits}")
    print(f"TLB Misses: {my_tlb.misses}")
    print(f"Page Faults: {my_page_table.page_faults}")
    
    # Calculate Hit Rate
    total_accesses = my_tlb.hits + my_tlb.misses
    if total_accesses > 0:
        hit_rate = (my_tlb.hits / total_accesses) * 100
        print(f"TLB Hit Rate: {hit_rate:.2f}%")

# --- Run the program ---
if __name__ == "__main__":
    print("=======================================")
    print("         RUNNING TEST 1 (BASIC)        ")
    print("=======================================")
    run_simulation_from_file("test1_basic.json")
    
    print("\n\n=======================================")
    print("    RUNNING TEST 2 (TRICKY EDGE CASE)  ")
    print("=======================================")
    run_simulation_from_file("test2_edge_case.json")

    print("\n\n=======================================")
    print("       RUNNING TEST 3 (FAULTS)         ")
    print("=======================================")
    print("\n\n=======================================")
    print("       RUNNING TEST 3 (FAULTS)         ")
    print("=======================================")
    
    # FORCE write the correct JSON data to the file to fix the empty file issue
    with open("test3_faults.json", "w") as f:
        f.write('''{
  "page_size": 32,
  "tlb_size": 4,
  "page_table_mappings": {
    "1": 10
  },
  "virtual_addresses": [40, 80, 120, 50]
}''')
        
    run_simulation_from_file("test3_faults.json")