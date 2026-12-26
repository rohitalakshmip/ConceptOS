text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

print(text[0:5])
print(text[5:10])
print(text[10:15])
print(text[15:20])
print(text[20:25])
print(text[25:])


chunk_size = 4

for start in range(0,len(text), chunk_size):
    end = start + chunk_size
    chunk = text[start:end] 
    print(chunk)


print("\n Chunking with Overlap : ")

chunk_size = 4
overlap = 1

step = chunk_size - overlap
for start in range(0,len(text), step):
    end = start + chunk_size
    chunk = text[start:end] 
    print(chunk)

    if end>= len(text):
        break