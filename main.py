entry = "Meet Flatpack, Santa's backup reindeer: antlers in a labelled bag, one Allen key, and the diagram is in Swedish."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
