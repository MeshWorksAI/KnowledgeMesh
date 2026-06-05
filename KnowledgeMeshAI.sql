CREATE TABLE users (
    id UUID PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);




CREATE TABLE documents (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),

    file_name TEXT NOT NULL,
    file_type TEXT, -- pdf, md, txt
    file_size BIGINT,

    storage_path TEXT, -- local/S3 path

    status TEXT NOT NULL, 
    -- UPLOADED, PROCESSING, INDEXED, FAILED

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);



CREATE TABLE document_chunks (
    id UUID PRIMARY KEY,
    document_id UUID REFERENCES documents(id) ON DELETE CASCADE,

    chunk_index INT,
    content TEXT NOT NULL,

    page_number INT,
    token_count INT,

    embedding_id TEXT, 
    -- ID used in Qdrant

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);



CREATE TABLE ingestion_jobs (
    id UUID PRIMARY KEY,
    document_id UUID REFERENCES documents(id) ON DELETE CASCADE,

    status TEXT NOT NULL,
    -- PENDING, PARSING, CHUNKING, EMBEDDING, INDEXING, COMPLETED, FAILED

    error_message TEXT,

    started_at TIMESTAMP,
    completed_at TIMESTAMP,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);



CREATE TABLE chat_sessions (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),

    title TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE chat_messages (
    id UUID PRIMARY KEY,
    session_id UUID REFERENCES chat_sessions(id) ON DELETE CASCADE,

    role TEXT NOT NULL, 
    -- USER / ASSISTANT

    content TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);




CREATE TABLE citations (
    id UUID PRIMARY KEY,
    message_id UUID REFERENCES chat_messages(id) ON DELETE CASCADE,

    document_id UUID REFERENCES documents(id),
    chunk_id UUID REFERENCES document_chunks(id),

    snippet TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);