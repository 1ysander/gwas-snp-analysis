"""Do any variants hit neuron maps and nowhere else?"""
from _data import overlaps

neurons, others = set(), set()
for name, hits in overlaps().items():
    group = neurons if "neuron" in name.lower() else others
    group.update(hits)
print(len(neurons), "hit neuron maps,", len(neurons - others), "exclusively")
