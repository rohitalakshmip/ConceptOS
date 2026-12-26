def chunk_pages(pages, chunk_size=500, overlap=50):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    chunks = []                 # Initialize variables
    chunk_id = 1                # Initialize variables

    step = chunk_size - overlap    # Calculate step size

    for page in pages:              #1 
 
        text = page["text"]         #2
        page_number = page["page"]  #3 Access PDF page information 

        if not text.strip():        #Skip empty pages
            continue

        for start in range(0, len(text), step):

            end = start + chunk_size
            chunk = text[start:end]

            chunks.append({              # Store the generated chunk
                "chunk_id": chunk_id,
                "page": page_number,
                "text": chunk
            })

            chunk_id += 1               # Increment the chunk ID

            if end >= len(text):
                break

    return chunks