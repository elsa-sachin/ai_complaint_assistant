import os
from langchain_community.vectorstores import FAISS

def create_vector_store(chunks,embeddings):

    

    index_path = "faiss_index"
    doc_path = "data\Appliance_Troubleshooting_Knowledge_Base.md"

    os.makedirs(index_path, exist_ok=True)  #If faiss_index/ doesn't exist, save_local() can fail.
    
    #If faiss index already exists , check the timestamps(to check if the there is new changes in the knowledge base i.e doc)
    
        
    index_file = os.path.join(index_path, "index.faiss")
    print("INDEX FILE :",index_file)

    if os.path.exists(index_file): # checking whether the index, the file inside the folder is prsent
        doc_modified = os.path.getmtime(doc_path)
        index_modified = os.path.getmtime(index_file)

        if doc_modified > index_modified :

            print("Knowledge base has been updated. Rebuilding FAISS index...") 

            vector_store = FAISS.from_documents(chunks,embeddings)
            vector_store.save_local(index_path)


            print("\nFAISS index rebuilt.\n")

        else:
            #No new updations,then load the existing
            print("Loading existing FAISS index")

            vector_store = FAISS.load_local(
                index_path,
                embeddings,
                allow_dangerous_deserialization=True
            )

    else:
        print("Index file is missing.Creating new index")
        vector_store = FAISS.from_documents(chunks,embeddings)
        vector_store.save_local(index_path)


        

    return vector_store











    # return FAISS.from_documents(chunks,embeddings)    # FAISS does the embedding internally in this step,
                                                       # each chunk is converted into its embeddinsg 




    