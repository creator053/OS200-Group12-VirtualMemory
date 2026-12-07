# Module 1 Owner: Issah Daniel Wunimi Hamid
import json  # Needed to read the JSON input files
import matplotlib.pyplot as plt  # Needed for the visual chart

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
        
    return my_tlb.hits, my_tlb.misses

# --- Run the program ---
if __name__ == "__main__":
    test_names = []
    all_hits = []
    all_misses = []

    # --- Run Test 1 ---
    print("=======================================")
    print("         RUNNING TEST 1 (BASIC)        ")
    print("=======================================")
    hits, misses = run_simulation_from_file("test1_basic.json")
    test_names.append("Test 1\n(Basic)")
    all_hits.append(hits)
    all_misses.append(misses)

    # --- Run Test 2 ---
    print("\n\n=======================================")
    print("    RUNNING TEST 2 (TRICKY EDGE CASE)  ")
    print("=======================================")
    hits, misses = run_simulation_from_file("test2_edge_case.json")
    test_names.append("Test 2\n(Edge Case)")
    all_hits.append(hits)
    all_misses.append(misses)

    # --- Run Test 3 ---
    print("\n\n=======================================")
    print("       RUNNING TEST 3 (FAULTS)         ")
    print("=======================================")
    
    # Force write the correct JSON data to prevent empty file errors
    with open("test3_faults.json", "w") as f:
        f.write('''{
  "page_size": 32,
  "tlb_size": 4,
  "page_table_mappings": {
    "1": 10
  },
  "virtual_addresses": [40, 80, 120, 50]
}''')
        
    hits, misses = run_simulation_from_file("test3_faults.json")
    test_names.append("Test 3\n(Faults)")
    all_hits.append(hits)
    all_misses.append(misses)

    # --- GENERATE THE CHART ---
    print("\n\nGenerating visual chart...")
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    x = range(len(test_names))
    width = 0.35

    bar1 = ax.bar([i - width/2 for i in x], all_hits, width, label='TLB Hits', color='green')
    bar2 = ax.bar([i + width/2 for i in x], all_misses, width, label='TLB Misses', color='red')

    ax.set_ylabel('Number of Accesses')
    ax.set_title('Module 1: TLB Hit vs Miss Comparison')
    ax.set_xticks(x)
    ax.set_xticklabels(test_names)
    ax.legend()

    ax.bar_label(bar1, padding=3)
    ax.bar_label(bar2, padding=3)

    fig.tight_layout()

    # Save the image (for your report)
    plt.savefig("tlb_comparison_chart.png")
    print("Chart successfully saved as 'tlb_comparison_chart.png'")

    # Show the chart on screen
    plt.show()

        # --- PRINT COMPARISON TABLE ---
    print("\n" + "="*55)
    print(f"{'Test Case':<20} | {'Hits':<10} | {'Misses':<10} | {'Hit Rate':<10}")
    print("-" * 55)
    
    for i in range(len(test_names)):
        # Clean up the test name (remove the newline for the table)
        clean_name = test_names[i].replace('\n', ' ')
        
        # Calculate hit rate for this specific test
        total = all_hits[i] + all_misses[i]
        if total > 0:
            rate = (all_hits[i] / total) * 100
        else:
            rate = 0.0
            
        print(f"{clean_name:<20} | {all_hits[i]:<10} | {all_misses[i]:<10} | {rate:.1f}%")
    print("="*55)