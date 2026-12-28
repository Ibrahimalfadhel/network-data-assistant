from assistant import get_network_stats
assert get_network_stats(technology="4G")["samples"] == 300
assert get_network_stats("Jeddah", "Operator B", "4G")["median_mbps"] == 40.64
assert get_network_stats(city="London")["median_mbps"] is None