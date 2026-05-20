from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser


model = init_chat_model(
    "mistral-medium-3-5",
)

class Movie(BaseModel):
    title:str
    release_year: Optional[int]
    genre:List[str]
    director:Optional[str]
    cast:List[str]
    rating:Optional[float]
    summary:str


parset = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
     ("system",
     "You are an expert movie information extractor."),
    
    ("human",
     """
     Extract useful information from the movie paragraph.

     Return:
     - Movie Name
     - Genre
     - Main Actors
     - Release Year
     - Story Summary
     - Overall Mood
     - Rating Mentioned

     Paragraph:
     {movie_paragraph}
     """)
])

para = input("Give me paragraph : ")

final_prompt = prompt.invoke(
    {"movie_paragraph":para}
)

response = model.invoke(final_prompt)

print(response.content)