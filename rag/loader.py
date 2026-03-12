
#SPLITTING AND CHUNKING ON MD FILE

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter,MarkdownHeaderTextSplitter

def load_and_split_documents(file_path):

    #Load md file
    loader = TextLoader(file_path,encoding="utf-8")
    documents = loader.load()

    full_text = documents[0].page_content
 


    #Define the md headings
    headers_to_split_on = [             #When you see a markdown header, treat it as metadata.
        ("#","appliance"),
        ("##","section")
    ]

    #Split based on markdon structure and 
    markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)

    #created each doc for each appliances and its section
    #.split_text is used over here, because md file is a whole text file 
    md_docs = markdown_splitter.split_text(full_text)
    md_docs = [doc for doc in md_docs if doc.metadata]
    # for i, doc in enumerate(md_docs):
    #     print(i, doc.metadata)


    #Further chunking each docs
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size = 120, chunk_overlap = 20)

    final_chunks = text_splitter.split_documents(md_docs)

    return final_chunks

