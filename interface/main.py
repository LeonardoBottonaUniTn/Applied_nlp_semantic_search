import streamlit as st
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))
from search_lyrics import Search


st.title("Semantic Song Search 🎵")

# Model selection dropdown
model_options = [
    "multi-qa-MiniLM-L6-cos-v1",
    "paraphrase-MiniLM-L6-v2",
    "all-mpnet-base-v2"
]
selected_model = st.selectbox("Select a model to use:", model_options)

query = st.text_input("Enter a song lyric...")

if query:
    st.write(f"Searching for: {query}")
    st.write(f"Using model: {selected_model}")
    st.write("---")
    
    results = Search.search_lyrics(query, selected_model)
    
    # Display results
    if results:
        for i, result in enumerate(results):
            with st.container():
                # Basic song info
                st.write(f"**Distance:** {result['distance']:.4f}")
                st.write(f"**Title:** {result.get('title', 'Unknown')}")
                st.write(f"**Artist:** {result.get('artist', 'Unknown')}")
                st.write(f"**Album:** {result.get('album', 'Unknown')}")
                
                # Show relevant passages if available
                if 'relevant_passages' in result:
                    st.write("**Most Relevant Parts:**")
                    for passage in result['relevant_passages']:
                        st.markdown(f"• **{passage['text']}** *(similarity: {passage['similarity']:.3f})*")
                
                # Lyrics with preview and expand functionality
                lyrics = result['lyrics']
                preview = lyrics[:200] + "..." if len(lyrics) > 200 else lyrics
                
                # Show preview (first 200 characters)
                st.write("**Lyrics Preview:**")
                st.text(preview)
                
                # Expandable full lyrics section
                with st.expander("Show Full Lyrics"):
                    if 'highlighted_lyrics' in result:
                        # Show highlighted version with relevant passages in bold
                        st.markdown(result['highlighted_lyrics'])
                    else:
                        # Fallback to regular lyrics if highlighting not available
                        st.text(lyrics)
                
                st.write("---")
    else:
        st.warning("No results found.")