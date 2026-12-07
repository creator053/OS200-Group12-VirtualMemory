def fifo(pages, num_frames):
    frames = []
    faults = 0
    history = []
    
    for p in pages:
        if p not in frames:
            faults += 1
            if len(frames) < num_frames:
                frames.append(p)
            else:
                frames.pop(0)
                frames.append(p)
        history.append((p, list(frames), p not in frames))
        
    return {"algorithm": "FIFO", "faults": faults, "history": history}


def lru(pages, num_frames):
    frames = []
    last_used = {}
    faults = 0
    history = []
    
    for i, p in enumerate(pages):
        if p not in frames:
            faults += 1
            if len(frames) < num_frames:
                frames.append(p)
            else:
                victim = min(frames, key=lambda x: last_used[x])
                frames.remove(victim)
                frames.append(p)
        last_used[p] = i
        history.append((p, list(frames), p not in frames))
        
    return {"algorithm": "LRU", "faults": faults, "history": history}


def optimal(pages, num_frames):
    frames = []
    faults = 0
    history = []
    
    for i, p in enumerate(pages):
        if p not in frames:
            faults += 1
            if len(frames) < num_frames:
                frames.append(p)
            else:
                future = pages[i + 1:]
                victim = max(frames, key=lambda x: future.index(x) if x in future else float("inf"))
                frames.remove(victim)
                frames.append(p)
        history.append((p, list(frames), p not in frames))
        
    return {"algorithm": "Optimal", "faults": faults, "history": history}
def clock(pages, num_frames):
    frames = []
    ref_bits = {}
    hand = 0
    faults = 0
    history = []
    
    for p in pages:
        if p not in frames:
            faults += 1
            if len(frames) < num_frames:
                frames.append(p)
                ref_bits[p] = 1
            else:
                while ref_bits[frames[hand]] == 1:
                    ref_bits[frames[hand]] = 0
                    hand = (hand + 1) % num_frames
                evicted = frames[hand]
                del ref_bits[evicted]
                frames[hand] = p
                ref_bits[p] = 1
                hand = (hand + 1) % num_frames
        else:
            ref_bits[p] = 1
        history.append((p, list(frames), p not in frames))
        
    return {"algorithm": "Clock", "faults": faults, "history": history}