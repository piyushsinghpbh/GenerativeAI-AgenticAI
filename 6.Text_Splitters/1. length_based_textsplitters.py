from langchain_text_splitters import CharacterTextSplitter

text ="""Key highlights include explicit lazy imports via the new lazy keyword,
 which delays module loading to speed up application startup times. It also introduces 
 built-in frozendict and sentinel objects, sets UTF-8 as the default text encoding, allows unpacking 
 inside comprehensions, and adds a new profiling package featuring the Tachyon sampling profiler. Available 
 on Python.org, this release receives full bugfix support until 2028 and security updates through October 2031"""

splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=100,
    chunk_overlap=0,
)

result = splitter.split_text(text)

print(result[0])